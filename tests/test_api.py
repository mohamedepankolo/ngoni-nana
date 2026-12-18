import io
import os
import sys
import wave
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RACINE))
sys.path.insert(0, str(RACINE / "asr_test" / "scripts"))

# Doivent être définies AVANT l'import de moteur.api : ce module construit son
# AgentVocal (et sa base de données) une seule fois, au chargement du module.
os.environ["API_TOKEN"] = "jeton-de-test"
DB_TEST = RACINE / "tests" / "_api_test.db"
# Repartir d'un fichier neuf à CHAQUE lancement (pas en fin de test) : sur
# Windows, SQLAlchemy/SQLite peut garder le fichier verrouillé après usage
# tant que le processus Python tourne, ce qui rend un `unlink` en fin de
# session peu fiable. Un fichier orphelin d'un run précédent (ex. process tué)
# ne gêne donc jamais le suivant. PermissionError : test_admin.py (collecté
# avant celui-ci) a déjà importé moteur.api et ouvert ce même fichier.
try:
    DB_TEST.unlink(missing_ok=True)
except PermissionError:
    pass
os.environ["DATABASE_URL"] = f"sqlite:///{DB_TEST}"

import pytest  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402

from moteur import api as moteur_api  # noqa: E402
from moteur import base_donnees as db  # noqa: E402
from moteur.api import _agent, _SessionLocal, app  # noqa: E402

ENTETES = {"Authorization": "Bearer jeton-de-test"}


@pytest.fixture(autouse=True)
def base_propre():
    """Vide les tables entre chaque test : la base de l'API est un fichier partagé
    entre les tests (module importé une seule fois), pas une base en mémoire isolée.
    """
    yield
    bd = _SessionLocal()
    for table in reversed(db.Base.metadata.sorted_tables):
        bd.execute(table.delete())
    bd.commit()
    bd.close()
    # Les id SQLite peuvent être réutilisés après un DELETE complet (pas de
    # mot-clé AUTOINCREMENT ici) : purge aussi l'état en mémoire de l'agent
    # pour qu'un session_id réutilisé ne retrouve pas l'état d'un test précédent.
    _agent._etats.clear()
    moteur_api._transcrire = None
    moteur_api._syntheser = None


def test_prechauffage_desactive_par_defaut(monkeypatch):
    # Doit rester silencieux/rapide par defaut (jamais charger le vrai modele
    # NeMo ni joindre le vrai Space HF a chaque lancement de la suite de
    # tests) : voir _cycle_de_vie, api.py.
    appels = []
    monkeypatch.setattr(moteur_api, "_obtenir_transcrire", lambda: appels.append("asr"))
    monkeypatch.setattr(moteur_api, "_obtenir_syntheser", lambda: appels.append("tts"))
    monkeypatch.delenv("NGONI_PREWARM", raising=False)
    with TestClient(app):
        pass
    assert appels == []


def test_prechauffage_actif_charge_asr_et_tts_au_demarrage(monkeypatch):
    appels = []
    monkeypatch.setattr(moteur_api, "_obtenir_transcrire", lambda: appels.append("asr"))
    monkeypatch.setattr(moteur_api, "_obtenir_syntheser", lambda: appels.append("tts"))
    monkeypatch.setenv("NGONI_PREWARM", "1")
    with TestClient(app):
        pass
    assert appels == ["asr", "tts"]


def test_health_ne_demande_aucune_authentification():
    client = TestClient(app)
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["base_de_donnees"] == "ok"


def test_endpoints_proteges_refusent_sans_jeton():
    client = TestClient(app)
    r = client.get("/modules")
    assert r.status_code == 401


def test_modules_liste_les_5_actions_du_menu():
    client = TestClient(app)
    r = client.get("/modules", headers=ENTETES)
    assert r.status_code == 200
    actions = {m["action"] for m in r.json()["modules"]}
    assert actions == {"vente", "depense", "capital", "client", "stock"}


def test_parcours_complet_session_puis_call(monkeypatch):
    # /session et /call synthetisent maintenant une reponse audio (menu
    # d'accueil, puis chaque reponse) : jamais le vrai TTS en test (reseau,
    # Space HF distant), voir test_prechauffage_desactive_par_defaut.
    monkeypatch.setattr(moteur_api, "_obtenir_syntheser", lambda: (lambda texte: _ecrire_wav_temporaire()))
    client = TestClient(app)

    bd = _SessionLocal()
    coop = db.Cooperative(nom="ABIC Dioïla")
    bd.add(coop)
    bd.commit()
    utilisatrice = db.Utilisatrice(code_anonyme="L01", telephone_hash="x", cooperative_id=coop.id)
    bd.add(utilisatrice)
    bd.commit()
    bd.refresh(utilisatrice)

    r = client.post("/session", json={"utilisatrice_id": utilisatrice.id}, headers=ENTETES)
    assert r.status_code == 200
    session_id = r.json()["session_id"]

    r = client.post("/call", headers=ENTETES, json={
        "session_id": session_id, "utilisatrice_id": utilisatrice.id,
        "texte": "n ye n ka paser sara kɛmɛ ni bi duuru",
    })
    assert r.status_code == 200
    corps = r.json()
    assert corps["intention"] == "depense"
    assert corps["action"] == "demander_confirmation"

    r = client.post("/call", headers=ENTETES, json={
        "session_id": session_id, "utilisatrice_id": utilisatrice.id, "texte": "owo",
    })
    assert r.json()["action"] == "enregistrer"

    r = client.get(f"/session/{session_id}", headers=ENTETES)
    assert r.json()["statut"] == "complete"


def test_session_renvoie_le_message_d_accueil_avec_menu(monkeypatch):
    """R2 (menu numérique) : /session doit renvoyer le menu, pas juste un id

    de session - sinon une utilisatrice qui vient d'appuyer sur le bouton
    n'a aucune idée de quoi dire/taper.
    """
    monkeypatch.setattr(moteur_api, "_obtenir_syntheser", lambda: (lambda texte: _ecrire_wav_temporaire()))
    client = TestClient(app)
    bd = _SessionLocal()
    coop = db.Cooperative(nom="ABIC Dioïla")
    bd.add(coop)
    bd.commit()
    u = db.Utilisatrice(code_anonyme="L01", telephone_hash="x", cooperative_id=coop.id)
    bd.add(u)
    bd.commit()
    bd.refresh(u)

    r = client.post("/session", json={"utilisatrice_id": u.id}, headers=ENTETES)
    assert r.status_code == 200
    corps = r.json()
    assert "feere" in corps["message"]  # un des mots-clés du menu (vente)
    assert corps["audio_base64"]


def test_call_avec_un_chiffre_de_menu_demarre_la_bonne_action(monkeypatch):
    """Taper "1" via /call (page de test, sans passer par le micro) démarre

    une vente, comme reconnaitre_choix_menu (moteur_decision.py).
    """
    monkeypatch.setattr(moteur_api, "_obtenir_syntheser", lambda: (lambda texte: _ecrire_wav_temporaire()))
    client = TestClient(app)
    bd = _SessionLocal()
    coop = db.Cooperative(nom="ABIC Dioïla")
    bd.add(coop)
    bd.commit()
    u = db.Utilisatrice(code_anonyme="L01", telephone_hash="x", cooperative_id=coop.id)
    bd.add(u)
    bd.commit()
    bd.refresh(u)
    session_id = client.post("/session", json={"utilisatrice_id": u.id}, headers=ENTETES).json()["session_id"]

    r = client.post("/call", headers=ENTETES,
                     json={"session_id": session_id, "utilisatrice_id": u.id, "texte": "1"})
    assert r.status_code == 200
    corps = r.json()
    assert corps["intention"] == "vente"
    assert corps["audio_base64"]


def test_bilan_agrege_les_transactions_de_lutilisatrice():
    """Écran "bilan" de l'application mobile (lecture seule)."""
    client = TestClient(app)
    bd = _SessionLocal()
    coop = db.Cooperative(nom="ABIC Dioïla")
    bd.add(coop)
    bd.commit()
    u = db.Utilisatrice(code_anonyme="L01", telephone_hash="x", cooperative_id=coop.id)
    bd.add(u)
    bd.commit()
    bd.refresh(u)
    db.enregistrer_transaction(bd, utilisatrice_id=u.id, type_="vente",
                                champs={"article": "mil", "quantite": 2, "montant_fcfa": 10_000})

    r = client.get(f"/bilan/{u.id}", headers=ENTETES)
    assert r.status_code == 200
    corps = r.json()
    assert corps["capital"] == 10_000
    assert corps["total_ventes"] == 10_000
    assert len(corps["transactions"]) == 1


def test_fiche_journal_refuse_sans_jeton():
    client = TestClient(app)
    r = client.get("/fiches/journal/1")
    assert r.status_code == 401


def test_fiches_generent_des_pdf_valides():
    client = TestClient(app)
    bd = _SessionLocal()
    coop = db.Cooperative(nom="ABIC Dioïla")
    bd.add(coop)
    bd.commit()
    u = db.Utilisatrice(code_anonyme="L02", telephone_hash="x", cooperative_id=coop.id)
    bd.add(u)
    bd.commit()
    bd.refresh(u)
    db.enregistrer_transaction(bd, utilisatrice_id=u.id, type_="vente",
                                champs={"article": "mil", "quantite": 2, "montant_fcfa": 10_000})
    db.enregistrer_mouvement_client(bd, utilisatrice_id=u.id, nom_client="mariam",
                                     montant_fcfa=2500, est_un_paiement=False)
    db.enregistrer_mouvement_fournisseur(bd, utilisatrice_id=u.id, nom_fournisseur="fanta",
                                          montant_fcfa=5000, est_un_paiement=False)
    db.enregistrer_mouvement_stock(bd, utilisatrice_id=u.id, article="riz", quantite=50)
    db.declarer_pret_sfd(bd, utilisatrice_id=u.id, nom_sfd="soro", montant_total_fcfa=25_000,
                          duree_mois=6, echeance_mensuelle_fcfa=5_000)

    routes = [
        f"/fiches/journal/{u.id}",
        f"/fiches/vente_credit/{u.id}?nom_client=mariam",
        f"/fiches/achat_credit/{u.id}?nom_fournisseur=fanta",
        f"/fiches/carte_stock/{u.id}?article=riz",
        f"/fiches/sfd/{u.id}",
    ]
    for route in routes:
        r = client.get(route, headers=ENTETES)
        assert r.status_code == 200, route
        assert r.headers["content-type"] == "application/pdf"
        assert "attachment" in r.headers["content-disposition"]
        assert r.content.startswith(b"%PDF")

    routes_apercu = [
        f"/fiches/apercu/journal/{u.id}",
        f"/fiches/apercu/vente_credit/{u.id}?nom_client=mariam",
        f"/fiches/apercu/achat_credit/{u.id}?nom_fournisseur=fanta",
        f"/fiches/apercu/carte_stock/{u.id}?article=riz",
        f"/fiches/apercu/sfd/{u.id}",
    ]
    for route in routes_apercu:
        r = client.get(route, headers=ENTETES)
        assert r.status_code == 200, route
        corps = r.json()
        assert corps["titre"]
        assert corps["colonnes"]
        assert len(corps["lignes"]) >= 1, route


def test_fiche_apercu_refuse_sans_jeton():
    client = TestClient(app)
    r = client.get("/fiches/apercu/journal/1")
    assert r.status_code == 401


def test_fiches_disponibles_liste_les_tiers_connus():
    client = TestClient(app)
    bd = _SessionLocal()
    coop = db.Cooperative(nom="ABIC Dioïla")
    bd.add(coop)
    bd.commit()
    u = db.Utilisatrice(code_anonyme="L03", telephone_hash="x", cooperative_id=coop.id)
    bd.add(u)
    bd.commit()
    bd.refresh(u)
    db.enregistrer_mouvement_client(bd, utilisatrice_id=u.id, nom_client="mariam",
                                     montant_fcfa=2500, est_un_paiement=False)

    r = client.get(f"/fiches/disponibles/{u.id}", headers=ENTETES)
    assert r.status_code == 200
    assert r.json()["clients"] == ["mariam"]


def _wav_silence(duree_s: float = 0.3) -> bytes:
    tampon = io.BytesIO()
    with wave.open(tampon, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(16000)
        w.writeframes(b"\x00\x00" * int(16000 * duree_s))
    return tampon.getvalue()


def test_call_audio_bout_en_bout_avec_asr_et_tts_factices(monkeypatch):
    """N'exerce pas les vrais modèles (ASR/TTS réels : voir README) : vérifie que
    /call_audio convertit bien l'audio (ffmpeg), appelle l'agent avec le texte
    transcrit, et renvoie une réponse audio encodée en base64.
    """
    monkeypatch.setattr(moteur_api, "_obtenir_transcrire",
                         lambda: (lambda chemin_wav: "n ye saga saba feere wa bi duuru"))
    monkeypatch.setattr(moteur_api, "_obtenir_syntheser",
                         lambda: (lambda texte: _ecrire_wav_temporaire()))

    client = TestClient(app)
    bd = _SessionLocal()
    coop = db.Cooperative(nom="ABIC Dioïla")
    bd.add(coop)
    bd.commit()
    u = db.Utilisatrice(code_anonyme="L01", telephone_hash="x", cooperative_id=coop.id)
    bd.add(u)
    bd.commit()
    bd.refresh(u)
    session_id = client.post("/session", json={"utilisatrice_id": u.id}, headers=ENTETES).json()["session_id"]

    r = client.post(
        "/call_audio", headers=ENTETES,
        data={"session_id": session_id, "utilisatrice_id": u.id},
        files={"fichier": ("tour.webm", _wav_silence(), "audio/wav")},
    )
    assert r.status_code == 200
    corps = r.json()
    assert corps["texte_reconnu"] == "n ye saga saba feere wa bi duuru"
    assert corps["intention"] == "vente"
    assert corps["audio_base64"]


def _ecrire_wav_temporaire() -> str:
    import tempfile
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as f:
        f.write(_wav_silence(0.2))
        return f.name


def _demarrer_session(client):
    # Ne mocke PAS _obtenir_syntheser ici (appelé par /session, qui synthétise
    # maintenant le message d'accueil) : un appelant qui veut tester un échec
    # TTS précis (ex. test_call_audio_echec_tts_...) doit pouvoir poser son
    # propre mock AVANT cet appel sans se le faire écraser. Les appelants qui
    # n'en ont rien à faire doivent donc poser un mock "qui marche" eux-mêmes.
    bd = _SessionLocal()
    coop = db.Cooperative(nom="ABIC Dioïla")
    bd.add(coop)
    bd.commit()
    u = db.Utilisatrice(code_anonyme="L01", telephone_hash="x", cooperative_id=coop.id)
    bd.add(u)
    bd.commit()
    bd.refresh(u)
    session_id = client.post("/session", json={"utilisatrice_id": u.id}, headers=ENTETES).json()["session_id"]
    return u.id, session_id


def test_call_audio_fichier_vide_renvoie_un_message_de_secours_sans_planter(monkeypatch):
    # Un enregistrement vide (micro coupe trop tot, upload interrompu) ne doit
    # jamais faire planter l'appel : l'utilisatrice doit entendre qu'il faut
    # reessayer, pas un silence suivi d'une erreur serveur brute.
    monkeypatch.setattr(moteur_api, "_obtenir_syntheser", lambda: (lambda texte: _ecrire_wav_temporaire()))
    client = TestClient(app)
    utilisatrice_id, session_id = _demarrer_session(client)

    r = client.post(
        "/call_audio", headers=ENTETES,
        data={"session_id": session_id, "utilisatrice_id": utilisatrice_id},
        files={"fichier": ("tour.webm", b"", "audio/webm")},
    )
    assert r.status_code == 200
    corps = r.json()
    assert corps["action"] == "reformuler"
    assert corps["audio_base64"]  # le clip de secours bundlé (assets/erreur.wav)


def test_call_audio_echec_asr_renvoie_un_message_de_secours_sans_planter(monkeypatch):
    # Fichier qui n'est pas un vrai audio : ffmpeg/convertir_en_wav doit
    # echouer (CalledProcessError), ce qui ne doit jamais remonter en 500.
    monkeypatch.setattr(moteur_api, "_obtenir_syntheser", lambda: (lambda texte: _ecrire_wav_temporaire()))
    client = TestClient(app)
    utilisatrice_id, session_id = _demarrer_session(client)

    r = client.post(
        "/call_audio", headers=ENTETES,
        data={"session_id": session_id, "utilisatrice_id": utilisatrice_id},
        files={"fichier": ("tour.webm", b"ceci n'est pas de l'audio", "audio/webm")},
    )
    assert r.status_code == 200
    corps = r.json()
    assert corps["action"] == "reformuler"
    assert corps["audio_base64"]


def test_call_audio_echec_tts_garde_quand_meme_le_message_du_moteur(monkeypatch):
    # Le moteur a bien traite la demande (le message texte est correct, et si
    # l'action est "enregistrer" la transaction est deja en base) : une panne
    # du TTS en ligne ne doit pas effacer ce resultat, seulement remplacer
    # l'audio genere par le clip de secours.
    monkeypatch.setattr(moteur_api, "_obtenir_transcrire",
                         lambda: (lambda chemin_wav: "n ye saga saba feere wa bi duuru"))

    def _tts_en_panne(*a, **k):
        raise RuntimeError("Space Gradio injoignable")
    monkeypatch.setattr(moteur_api, "_obtenir_syntheser", lambda: _tts_en_panne)

    client = TestClient(app)
    utilisatrice_id, session_id = _demarrer_session(client)

    r = client.post(
        "/call_audio", headers=ENTETES,
        data={"session_id": session_id, "utilisatrice_id": utilisatrice_id},
        files={"fichier": ("tour.webm", _wav_silence(), "audio/wav")},
    )
    assert r.status_code == 200
    corps = r.json()
    assert corps["intention"] == "vente"
    assert corps["action"] == "demander_confirmation"
    assert corps["audio_base64"]  # clip de secours, pas l'audio genere (qui a echoue)


# --- Inscription / connexion (comptes réels, voir #vueAuth, index.html) ---

def test_inscription_puis_connexion():
    client = TestClient(app)
    r = client.post("/inscription", headers=ENTETES, json={
        "nom": "Fatoumata", "telephone": "70000000", "code_pin": "1234", "site": "Dioïla",
    })
    assert r.status_code == 200
    corps = r.json()
    assert corps["nom"] == "Fatoumata"
    utilisatrice_id = corps["utilisatrice_id"]

    r = client.post("/connexion", headers=ENTETES, json={"telephone": "70000000", "code_pin": "1234"})
    assert r.status_code == 200
    assert r.json() == {"utilisatrice_id": utilisatrice_id, "nom": "Fatoumata"}


def test_inscription_refuse_un_telephone_deja_utilise():
    client = TestClient(app)
    corps = {"nom": "Fatoumata", "telephone": "70000000", "code_pin": "1234", "site": "Dioïla"}
    assert client.post("/inscription", headers=ENTETES, json=corps).status_code == 200
    r = client.post("/inscription", headers=ENTETES, json={**corps, "nom": "Aïssata"})
    assert r.status_code == 409


def test_inscription_refuse_un_pin_qui_n_a_pas_4_chiffres():
    client = TestClient(app)
    r = client.post("/inscription", headers=ENTETES, json={
        "nom": "Fatoumata", "telephone": "70000000", "code_pin": "12", "site": "Dioïla",
    })
    assert r.status_code == 422


def test_connexion_refuse_un_mauvais_code_pin():
    client = TestClient(app)
    client.post("/inscription", headers=ENTETES, json={
        "nom": "Fatoumata", "telephone": "70000000", "code_pin": "1234", "site": "Dioïla",
    })
    r = client.post("/connexion", headers=ENTETES, json={"telephone": "70000000", "code_pin": "0000"})
    assert r.status_code == 401


def test_inscription_et_connexion_refusent_sans_jeton():
    client = TestClient(app)
    assert client.post("/inscription", json={
        "nom": "Fatoumata", "telephone": "70000000", "code_pin": "1234", "site": "Dioïla",
    }).status_code == 401
    assert client.post("/connexion", json={"telephone": "70000000", "code_pin": "1234"}).status_code == 401


# --- Profil complet (MODULE 0, onboarding + écran Profil) ---

def _inscrire(client, telephone="70000001"):
    r = client.post("/inscription", headers=ENTETES, json={
        "nom": "Fatoumata", "telephone": telephone, "code_pin": "1234", "site": "Dioïla",
    })
    return r.json()["utilisatrice_id"]


def test_profil_put_get_roundtrip():
    client = TestClient(app)
    utilisatrice_id = _inscrire(client)

    r = client.put(f"/profil/{utilisatrice_id}", headers=ENTETES, json={
        "age": 34, "genre": "Femme", "quartier": "Sirakoro",
        "nom_entreprise": "Savons Fatoumata", "secteur_activite": "Artisanat",
        "anciennete_annees": 5,
        "capital_fcfa": 20000, "chiffre_affaires_mensuel_estime_fcfa": 50000,
        "charges_mensuelles_texte": "Transport, loyer", "besoin_financement_fcfa": 100000,
        "consentement_donnees": True, "canal_contact_prefere": "whatsapp",
    })
    assert r.status_code == 200

    r = client.get(f"/profil/{utilisatrice_id}", headers=ENTETES)
    assert r.status_code == 200
    profil = r.json()
    assert profil["age"] == 34
    assert profil["genre"] == "Femme"
    assert profil["nom_entreprise"] == "Savons Fatoumata"
    assert profil["secteur_activite"] == "Artisanat"
    assert profil["capital_fcfa"] == 20000
    assert profil["consentement_donnees"] is True
    assert profil["canal_contact_prefere"] == "whatsapp"


def test_profil_mise_a_jour_partielle_conserve_les_autres_champs():
    client = TestClient(app)
    utilisatrice_id = _inscrire(client)

    client.put(f"/profil/{utilisatrice_id}", headers=ENTETES, json={"age": 28, "genre": "Femme"})
    r = client.put(f"/profil/{utilisatrice_id}", headers=ENTETES, json={"nom_entreprise": "Couture Awa"})
    assert r.status_code == 200

    profil = client.get(f"/profil/{utilisatrice_id}", headers=ENTETES).json()
    assert profil["age"] == 28
    assert profil["genre"] == "Femme"
    assert profil["nom_entreprise"] == "Couture Awa"


def test_profil_refuse_sans_jeton():
    client = TestClient(app)
    utilisatrice_id = _inscrire(client)
    assert client.put(f"/profil/{utilisatrice_id}", json={"age": 30}).status_code == 401
    assert client.get(f"/profil/{utilisatrice_id}").status_code == 401


def test_photo_profil_suit_le_compte_entre_deux_connexions():
    # Simule le scenario "telephone perdu, connexion depuis un autre appareil" :
    # la photo doit etre lisible via un 2e client sans rien partager d'autre
    # que utilisatrice_id (comme le reste du profil).
    client = TestClient(app)
    utilisatrice_id = _inscrire(client)
    photo = "data:image/jpeg;base64,abc123"

    r = client.put(f"/profil/{utilisatrice_id}", headers=ENTETES, json={"photo_profil": photo})
    assert r.status_code == 200

    autre_appareil = TestClient(app)
    profil = autre_appareil.get(f"/profil/{utilisatrice_id}", headers=ENTETES).json()
    assert profil["photo_profil"] == photo

    r = client.put(f"/profil/{utilisatrice_id}", headers=ENTETES, json={"photo_profil": ""})
    assert r.status_code == 200
    assert client.get(f"/profil/{utilisatrice_id}", headers=ENTETES).json()["photo_profil"] == ""


def test_articles_ajout_puis_lecture_roundtrip():
    client = TestClient(app)
    utilisatrice_id = _inscrire(client)

    r = client.post(f"/profil/{utilisatrice_id}/articles", headers=ENTETES,
                     json={"articles": ["Riz", "Mil", "Savon"]})
    assert r.status_code == 200
    assert r.json() == {"articles": ["Riz", "Mil", "Savon"]}

    r = client.get(f"/profil/{utilisatrice_id}/articles", headers=ENTETES)
    assert r.status_code == 200
    assert r.json() == {"articles": ["Riz", "Mil", "Savon"]}


def test_articles_ajout_ignore_les_doublons_insensibles_a_la_casse():
    client = TestClient(app)
    utilisatrice_id = _inscrire(client)

    client.post(f"/profil/{utilisatrice_id}/articles", headers=ENTETES, json={"articles": ["Riz"]})
    r = client.post(f"/profil/{utilisatrice_id}/articles", headers=ENTETES, json={"articles": ["riz", "Mil"]})

    assert r.json() == {"articles": ["Riz", "Mil"]}


def test_articles_refusent_sans_jeton():
    client = TestClient(app)
    utilisatrice_id = _inscrire(client)
    assert client.post(f"/profil/{utilisatrice_id}/articles", json={"articles": ["Riz"]}).status_code == 401
    assert client.get(f"/profil/{utilisatrice_id}/articles").status_code == 401
