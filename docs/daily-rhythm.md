# Daily operating rhythm — subah data tayyar, dopahar re-check

Owner direction 12 Dec 2026: tracking example — upload hua ya
nahi, bande ko follow-up karna hai (email ya team message),
14-day limit hai lekin hum din mein ek martaba chalayenge,
12 baje / 1 baje dobara kar lenge, subah aayein to saara data
ho, kahani clear ho.

## Roz ka schedule (design, team confirm karegi)

| Waqt | Kya hota hai | Kaun |
|---|---|---|
| 07:00 subah run | Scheduler Octane export/API pull, quantitative check, findings update, run report + tracking board tayyar. Team aaye to data saamne hai. | System (scheduled job, bank ke andar) |
| Subah standup | Kontrolleinheit board dekhti hai: nayi findings, purani open, kis Bearbeiter ke paas atki hain. | Houda / Kontrolleinheit + Werkstudent |
| Din mein follow-up | Har open finding par follow-up draft: email (insaan approve karke bhejega), Teams message draft, ya TIM task. System khud kuch nahi bhejta. | Werkstudent draft, insaan approve |
| 12:00 / 13:00 midday re-check | Fresh Octane data dobara pull, verify loop: upload ho gaya to finding verified ki taraf, nahi hua to open rehti hai, jawab record hota hai. | System + Werkstudent report check |
| Shaam summary | Din ka hisaab: kitni band huin, kitni open, kal kis ko follow-up hai. | Run report |

Quarterly quantitative wave (4x/year) aur qualitative wave
(2x/year) isi rhythm par chalti hain — daily run un waves ke
darmiyan tracking ko zinda rakhta hai, taake wave ke din
surprise na ho.

## Tracking board — har Bearbeiter ki kahani ek nazar mein

Har finding ki ek line, board par ye columns:

- SE-Auftrag + application + Bearbeiter + Verantwortlicher
- Kya missing hai (document / 3 mahine se purana / four-eyes)
- Finding kab bani (first_seen), due date, kitne din open
- Reminder kab gaya (sent date, kis ne approve kiya, message-id)
- Jawab aaya ya nahi, kab aaya, kya kaha
- Midday re-check: upload verified hua ya ab bhi missing
- State: NEU / DOKUMENT_FEHLT / ERINNERT / ANTWORT_ERHALTEN /
  ERNEUT_PRUEFEN / QUALITATIV / MENSCH_ENTSCHEIDET /
  ABGESCHLOSSEN / ESKALIERT
- Agla follow-up kab hai

Board Excel/JSON findings se banta hai aaj; TIM aane par wahi
board TIM task list ban jayegi, SharePoint band honay ke baad
Q1 mein Outlook email hi follow-up channel hai.

## Follow-up channels — teeno, insaan ke haath mein

1. **Email** — system draft banata hai (`draft_reminder`),
   insaan approve karke bhejta hai, sent date + message-id
   outbox mein record hota hai. Auto-send kabhi nahi.
2. **Teams message** — chhota draft team channel/Bearbeiter ke
   liye, insaan bhejta hai. Jawab aaye to reply summary record.
3. **TIM task** (planned) — ek task per finding, assignee
   Bearbeiter, due date, 14-day reminder TIM khud chalaye ga
   jab workflow live hoga.

## 14-day timer + daily visibility

- Reminder har 14 din baad (`reminder_days: 14` in
  `se-rules.yaml`), max 3 reminders, phir escalation insaan
  owner ke paas. Ye interview wali baat hai: reminder har
  do haftay.
- Daily run timer ko badalta nahi — wo sirf roz dikhata hai
  ke kya atka hai, taake 14 din chup chaap na guzar jayein.
  Upload ho jaye to midday re-check usi din pakad lega,
  agle reminder ka intezaar nahi hoga.
- Jawab par bharosa nahi: band sirf fresh data verify +
  insaan accept par hota hai, roz ke run mein bhi wahi rule.

## Misal — ek din ki kahani

07:00 run: 812 Aufträge, 41 findings open, 6 nayi. Board par
Anna ke 3 documents missing, 12 din se reminder gaya hua.
10:00 Werkstudent Anna ko Teams draft bhejta hai (approve
Houda). 11:30 Anna upload kar deti hai aur jawab deti hai.
13:00 midday re-check: fresh data mein documents maujood,
finding verified ki taraf, Kontrolleinheit accept kare to
band. Baaki 38 findings board par open, kal ka follow-up
tayyar. Subah team aayi thi to kahani pehle se clear thi.
