# השפעת 7 באוקטובר על החשיפה של מערכות ישראליות באינטרנט (Shodan)

פרויקט **OSINT/Awareness** קצר שמבצע חיפושי Shodan ממוקדים בישראל, סופר תוצאות (Counts) ומציג טבלה וגרף פשוטים.
המטרה: **העלאת מודעות** לחשיפות בסיסיות (RDP/SSH/DB/IoT/ICS) בישראל אחרי 7 באוקטובר — בלי לפרסם פרטים מזהים, ובלי לבצע כל פעולת ניצול.

> ⚠️ אתיקה ושימוש אחראי: הפרויקט מיועד למטרות למידה, מחקר ואינדוקציה בלבד. אל תבצעו שימוש החורג מכללי החוק, האתיקה וה־ToS של Shodan. הימנעו מפרסום פרטים מזהים (IP/Hostnames) ושמרו על פרטיות.

---

## מה הפרויקט עושה
- מריץ **4–8 שאילתות נפוצות** ל־Shodan על `country:"IL"` (ישראל).
- לכל שאילתה מבוצעת קריאת **Count** בלבד – מתקבל מספר כולל של תוצאות.
- שומר קובץ CSV בתיקיית `outputs/` עם התוצאות ע״פ תאריך.
- מצייר **Bar Chart** (matplotlib) ושומר תמונה ל־`outputs/`.
- מציג טבלה בטקסט (עם `tabulate`).

---

## התקנה והרצה (Windows)
1) התקן/י Python 3.11+ (ודאו שסימון “Add Python to PATH” מסומן).
2) הורידו/שבטו את התיקייה הזו למחשב.
3) פתחו **PowerShell** בתיקייה של הפרויקט והפעילו:
```powershell
python -m venv .venv
.\.venv\Scripts\activate
pip install --upgrade pip
pip install -r requirements.txt
copy .env.example .env
notepad .env   # הדביקו את ה-API Key שלכם
python main.py
```
> אם `copy` לא עובד, אפשר להעתיק ידנית את הקובץ `.env.example` ל-`.env`.

4) התוצרים יישמרו בתיקיית `outputs/`:
   - `exposure_counts_YYYY-MM-DD.csv`
   - `exposure_bar_YYYY-MM-DD.png`

---

## הגדרת מפתח API
- צרו חשבון ב־Shodan וקבלו **API Key**.
- בקובץ `.env` שימו:
```
SHODAN_API_KEY=הדביקו_כאן_את_המפתח
COUNTRY=IL
```
- ניתן לשנות/להרחיב את ה־queries ב־`main.py` לפי הצורך.

---

## שאילתות ברירת מחדל (ניתנות לשינוי)
- RDP – `port:3389 country:"IL"`
- SSH – `port:22 country:"IL"`
- Cameras – `title:"webcam" country:"IL"`
- Elasticsearch – `port:9200 country:"IL"`
- MongoDB – `port:27017 country:"IL"`
- Redis – `port:6379 country:"IL"`
- MySQL – `port:3306 country:"IL"`
- ICS/Modbus – `port:502 country:"IL"`

> אפשר להוסיף גם Kibana (`port:5601`), PostgreSQL (`5432`), VNC (`5900`), WinRM (`5985,5986`), ועוד.

---

## קבצים חשובים
- `main.py` – קוד ההרצה.
- `requirements.txt` – חבילות Python.
- `.env.example` – דוגמה לקובץ משתני סביבה.
- `outputs/` – תוצרי הרצה (CSV/PNG).

---

## GitHub – הצעה ל־README קצר
1) תיאור קצר: מטרות הפרויקט (Awareness בלבד), איך מריצים, ומה מקבלים.
2) צילום מסך של הגרף מטיקיית `outputs/`.
3) דיסקליימר אתי ברור (אין פרסום IP/Hostnames, אין שימוש לרעה).

---

## טיוטת פוסט LinkedIn (עברית)
> **הכותרת:** מה למדתי מ־7 באוקטובר על חשיפות דיגיטליות בישראל (Shodan Project)  
>
> אחרי 7 באוקטובר הבנתי שהחזית היא לא רק פיזית. בדקתי עם Shodan אילו שירותים עדיין חשופים בישראל – RDP, מצלמות, DBs ואפילו ICS.  
> בניתי סקריפט קצר שסופר חשיפות (Counts) ומציג גרף פשוט. המטרה: **מודעות**. לא פורסמו פרטים מזהים, לא נעשתה כל פעולה התקפית.  
> למה זה חשוב? כי לפעמים חוליה אחת קטנה – מצלמה פתוחה, RDP ללא MFA – היא ההבדל בין “הכול בסדר” לבין אירוע חמור.  
> את הקוד העליתי ל־GitHub (בתגובות). נשמח לשמוע מה הייתם מוסיפים/משנים.  
> #CyberSecurity #OSINT #Shodan #Israel #Awareness #OpenToWork

---

## רישוי
MIT License – ראו קובץ `LICENSE`.
