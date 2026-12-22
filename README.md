# Flask Git Assignment
Repository: https://github.com/veerbhadrasinh-8/git-github-flask-assignment

## Run
```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export MONGO_URI=mongodb://127.0.0.1:27017
python app.py
```
Start MongoDB separately, then visit http://127.0.0.1:5000.
POST /submittodoitem accepts JSON or form data. Name and description required.
Optional fields: itemId, itemUuid, itemHash. Item Hash is an assignment form field.

## Git history
Branches retain task work; backup_before_reset preserves the pre-reset history.
Soft reset moves HEAD but preserves the index, so UUID and Hash remain staged.
The recommit therefore includes all three fields. Original sequential commits remain
on backup_before_reset. Rebase skips equivalent patches already in main; it does
not squash them. See the documentation for exact commands and evidence.

## SSH verification completed
The user registered an SSH key and completed authentication and cloning via SSH.
Original Terminal screenshots are in evidence/ssh_authentication.png and evidence/ssh_clone.png
and embedded in Assignment_Documentation.docx. Initial project setup used HTTPS;
the later SSH clone verifies the required SSH workflow.

## Submission
Upload only Git_and_GitHub_VeerbhadrasinhJadeja.zip to the submission portal.
