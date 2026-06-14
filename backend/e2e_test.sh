#!/usr/bin/env bash
# End-to-end test harness — backend API + DB + auth guards (MySQL-backed).
BASE="http://127.0.0.1:5000"
MYSQL=/c/xampp/mysql/bin/mysql.exe
PASS=0; FAIL=0; FAILED=()

jget(){ python -c "import sys,json;d=json.load(sys.stdin);print(d$1)" 2>/dev/null; }

# chk METHOD PATH EXPECTED LABEL [TOKEN] [DATA]
chk(){
  local m=$1 p=$2 exp=$3 label=$4 tok=$5 data=$6
  local a=(-s -o /tmp/body -w '%{http_code}' -X "$m" "$BASE$p")
  [ -n "$tok" ] && a+=(-H "Authorization: Bearer $tok")
  [ -n "$data" ] && a+=(-H "Content-Type: application/json" -d "$data")
  local code; code=$(curl "${a[@]}")
  if [ "$code" = "$exp" ]; then PASS=$((PASS+1)); printf "  PASS [%s] %-6s %-42s %s\n" "$code" "$m" "$p" "$label"
  else FAIL=$((FAIL+1)); FAILED+=("$m $p -> got $code exp $exp ($label)"); printf "  FAIL [got %s exp %s] %-6s %-40s %s\n" "$code" "$exp" "$m" "$p" "$label"; fi
}

echo "### health"; curl -s $BASE/health; echo

# ---- tokens ----
ADMTOK=$(curl -s -X POST -H "Content-Type: application/json" -d '{"email":"admin@chaletmobile.dz","password":"Admin123!"}' $BASE/api/auth/login | jget "['access_token']")
AGTOK=$(curl -s -X POST -H "Content-Type: application/json" -d '{"email":"agent@chaletmobile.dz","password":"Agent123!"}' $BASE/api/auth/login | jget "['access_token']")
RB="cli$RANDOM"
curl -s -X POST -H "Content-Type: application/json" -d "{\"full_name\":\"Cli\",\"email\":\"$RB@x.dz\",\"password\":\"Test123!\"}" $BASE/api/auth/register >/dev/null
CLTOK=$(curl -s -X POST -H "Content-Type: application/json" -d "{\"email\":\"$RB@x.dz\",\"password\":\"Test123!\"}" $BASE/api/auth/login | jget "['access_token']")
echo "tokens: admin=${ADMTOK:+ok} agent=${AGTOK:+ok} client=${CLTOK:+ok}"

echo ""; echo "### AUTH"
chk POST /api/auth/register 201 "register new client" "" "{\"full_name\":\"N\",\"email\":\"n$RANDOM@x.dz\",\"password\":\"Test123!\"}"
chk POST /api/auth/register 409 "register duplicate email" "" "{\"full_name\":\"N\",\"email\":\"$RB@x.dz\",\"password\":\"Test123!\"}"
chk POST /api/auth/login 401 "login wrong password" "" '{"email":"admin@chaletmobile.dz","password":"WRONG"}'
chk GET  /api/auth/me 200 "me (client)" "$CLTOK"
chk GET  /api/auth/me 401 "me (no token)" ""
chk GET  /api/auth/users 200 "users (admin)" "$ADMTOK"
chk GET  /api/auth/users 403 "users (client forbidden)" "$CLTOK"
chk GET  /api/auth/users 401 "users (no token)" ""
chk GET  /api/auth/agents/pending 200 "pending agents (admin)" "$ADMTOK"
chk GET  /api/auth/dashboard-stats 200 "dashboard-stats (admin)" "$ADMTOK"
chk GET  /api/auth/agent-stats 200 "agent-stats (agent)" "$AGTOK"
# pending-agent flow + approve (the path we fixed)
PA="agt$RANDOM"
PENDID=$(curl -s -X POST -H "Content-Type: application/json" -d "{\"full_name\":\"PA\",\"email\":\"$PA@x.dz\",\"phone\":\"06\",\"password\":\"Test123!\",\"account_type\":\"agent\"}" $BASE/api/auth/register | jget "['user']['id']")
chk POST /api/auth/login 403 "pending agent cannot login" "" "{\"email\":\"$PA@x.dz\",\"password\":\"Test123!\"}"
chk PUT  /api/auth/agents/$PENDID/approve 200 "approve agent (FIXED path)" "$ADMTOK"
chk POST /api/auth/login 200 "approved agent can login" "" "{\"email\":\"$PA@x.dz\",\"password\":\"Test123!\"}"
PA2="agt$RANDOM"
PID2=$(curl -s -X POST -H "Content-Type: application/json" -d "{\"full_name\":\"PA2\",\"email\":\"$PA2@x.dz\",\"phone\":\"06\",\"password\":\"Test123!\",\"account_type\":\"agent\"}" $BASE/api/auth/register | jget "['user']['id']")
chk PUT  /api/auth/agents/$PID2/reject 200 "reject agent (FIXED path)" "$ADMTOK"

echo ""; echo "### QUOTES"
QID=$(curl -s -X POST -H "Content-Type: application/json" -d '{"client_name":"E2E","email":"e2e@x.dz","model":"Compact","total_price":135,"options":[{"name":"o","price":1000}]}' $BASE/api/quotes/submit | jget "['quote']['id']")
QDEL=$(curl -s -X POST -H "Content-Type: application/json" -d '{"client_name":"Del","email":"del@x.dz","total_price":1}' $BASE/api/quotes/submit | jget "['quote']['id']")
echo "created quotes: QID=$QID QDEL=$QDEL"
chk GET  /api/quotes 200 "list quotes (agent)" "$AGTOK"
chk GET  /api/quotes 401 "list quotes (no token)" ""
chk GET  /api/quotes 403 "list quotes (client forbidden)" "$CLTOK"
chk GET  /api/quotes/$QID 200 "get one quote (agent)" "$AGTOK"
chk PUT  /api/quotes/$QID/status 200 "status -> Annule (FIXED)" "$AGTOK" '{"status":"Annule"}'
chk PUT  /api/quotes/$QID/status 400 "status invalid rejected" "$AGTOK" '{"status":"Zzz"}'
chk PUT  /api/quotes/$QID/note 200 "note (agent)" "$AGTOK" '{"agent_note":"hello"}'
chk PUT  /api/quotes/$QID/update 200 "update quote (FIXED route)" "" '{"model":"Luxe","total_price":450,"wilaya":"Blida"}'
chk PUT  /api/quotes/$QID/demander-visite 200 "demander-visite (public)" "" '{"visite_date":"2026-07-01","visite_heure":"10:00"}'
chk PUT  /api/quotes/$QID/confirmer-visite 200 "confirmer-visite (agent)" "$AGTOK" '{"visite_date":"2026-07-02","visite_heure":"11:00"}'
chk PUT  /api/quotes/$QID/construction 200 "construction (agent)" "$AGTOK" '{"construction_progress":40,"status":"En construction"}'
chk PUT  /api/quotes/$QID/facture 200 "facture (agent)" "$AGTOK" '{"facture_finale":500000,"facture_validee":true}'
chk POST /api/quotes/$QID/versement 200 "add versement (agent)" "$AGTOK" '{"montant":100000,"date":"2026-06-14","note":"acompte"}'
chk DELETE /api/quotes/$QID/versement/0 200 "delete versement (agent)" "$AGTOK"
chk PUT  /api/quotes/$QID/assign 200 "assign agent (admin)" "$ADMTOK" '{"agent_id":2}'
chk POST /api/quotes/client-message 200 "client-message (public)" "" '{"email":"e2e@x.dz","message":"question"}'
chk DELETE /api/quotes/$QDEL 200 "delete quote (admin)" "$ADMTOK"
chk DELETE /api/quotes/$QDEL 404 "delete missing quote 404" "$ADMTOK"

echo ""; echo "### CONTACT"
CID=$(curl -s -X POST -H "Content-Type: application/json" -d '{"name":"E2E","email":"e2ec@x.dz","message":"hi"}' $BASE/api/contact | jget "['contact']['id']")
CDEL=$(curl -s -X POST -H "Content-Type: application/json" -d '{"name":"Del","email":"d@x.dz","message":"x"}' $BASE/api/contact | jget "['contact']['id']")
chk GET  /api/contact 200 "list contacts (agent)" "$AGTOK"
chk GET  /api/contact 401 "list contacts (no token)" ""
chk PUT  /api/contact/$CID/status 200 "contact status (agent)" "$AGTOK" '{"status":"lu"}'
chk PUT  /api/contact/$CID/reply 200 "contact reply (agent)" "$AGTOK" '{"reply":"merci"}'
chk GET  "/api/contact/my-replies?email=e2ec@x.dz" 200 "my-replies (public)" ""
chk DELETE /api/contact/$CDEL 200 "delete contact (admin)" "$ADMTOK"

echo ""; echo "### INTERNAL MESSAGING"
chk GET  /api/internal/contacts 200 "internal contacts (agent)" "$AGTOK"
MSGID=$(curl -s -X POST -H "Content-Type: application/json" -H "Authorization: Bearer $AGTOK" -d '{"receiver_id":1,"content":"hello admin"}' $BASE/api/internal/messages | jget "['message']['id']")
echo "internal msg id: $MSGID"
chk GET  /api/internal/messages 200 "internal messages (agent)" "$AGTOK"
chk GET  /api/internal/unread-count 200 "unread-count (admin)" "$ADMTOK"
chk PUT  /api/internal/messages/$MSGID/read 200 "mark read (admin=receiver)" "$ADMTOK"

echo ""; echo "### SECURITY: destructive route disabled"
chk GET  /reset-db 403 "/reset-db disabled" ""

echo ""; echo "### DB reflection (MySQL)"
"$MYSQL" -uroot --host=127.0.0.1 chalet_mobile_db -N -e "SELECT CONCAT('users=',(SELECT COUNT(*) FROM users),' quotes=',(SELECT COUNT(*) FROM quote_requests),' contacts=',(SELECT COUNT(*) FROM contact_messages),' internal=',(SELECT COUNT(*) FROM internal_messages));"
echo -n "quote $QID persisted in MySQL: "
"$MYSQL" -uroot --host=127.0.0.1 chalet_mobile_db -N -e "SELECT CONCAT(model,'/',total_price,'/',status,'/facture=',facture_finale) FROM quote_requests WHERE id=$QID;"
echo -n "internal message persisted: "
"$MYSQL" -uroot --host=127.0.0.1 chalet_mobile_db -N -e "SELECT CONCAT(content,' read=',is_read) FROM internal_messages WHERE id=$MSGID;"

echo ""; echo "=================================================="
echo "BACKEND RESULT: PASS=$PASS  FAIL=$FAIL"
for f in "${FAILED[@]}"; do echo "  - $f"; done
echo "=================================================="
