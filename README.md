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

## Pending manual requirement
SSH key registration and SSH clone require account authorization (admin:public_key
scope unavailable). Initial clone used HTTPS. Do not claim SSH setup completed.
Use GitHub Settings > SSH and GPG keys to add your public key, then:
```sh
ssh-keygen -t ed25519 -C "YOUR_EMAIL"
# Add only ~/.ssh/id_ed25519.pub to GitHub; never share the private key.
ssh -T git@github.com
git clone git@github.com:veerbhadrasinh-8/git-github-flask-assignment.git
```
Capture real SSH setup/clone screenshots and add them to the report before submission.
Upload only the final ZIP to your submission portal.
