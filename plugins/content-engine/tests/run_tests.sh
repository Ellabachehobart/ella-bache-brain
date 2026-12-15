#!/bin/sh
# Break tests for the content-engine 5.6.0 method check. Run from anywhere.
D=$(cd "$(dirname "$0")" && pwd); S="$D/../skills/content/scripts"; fail=0
expect() { python3 "$S/check_method.py" "$D/$1" --today 02/12/2026 >/dev/null; r=$?; [ "$r" = "$2" ] && echo "ok   $1" || { echo "FAIL $1 (exit $r, wanted $2)"; fail=1; }; }
expect good.md 0; expect t8-operational.md 0; expect t9-one-post.md 0; expect t10-multi-not-approved.md 1; expect t11-one-post-combined-tick.md 1
expect t12-standalone.md 0; expect t13-standalone-no-narrator.md 1; expect t14-standalone-operational-job.md 1; expect t15-campaign-starting-text.md 1
for t in t1-unapproved t2-old-draft t3-offer-as-discovery t4-stale-card-a t5-objections t6-missing-field t7-other-spoke; do expect $t.md 1; done
echo "x" > /tmp/ce-cap.txt
for sc in score_content score_facebook score_tiktok score_linkedin; do python3 "$S/$sc.py" /tmp/ce-cap.txt >/dev/null 2>&1; r=$?; [ "$r" = 3 ] && echo "ok   $sc refuses without a record" || { echo "FAIL $sc (exit $r)"; fail=1; }; done
exit $fail
