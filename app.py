import streamlit as st
import random
import time

st.set_page_config(page_title="Python Quiz — Antony Ruffina", page_icon="🧠", layout="centered")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&family=Inter:wght@400;600;700&display=swap');
.stApp { background: #0a0a0a; }
h1,h2,h3,p,label,div,span { color: #f8fafc; }
* { font-family: 'Inter', sans-serif; }

.stButton > button {
  background: #f8fafc !important; color: #0a0a0a !important;
  border: none !important; border-radius: 8px !important;
  padding: 0.65rem 2rem !important; font-weight: 700 !important;
  width: 100% !important; font-size: 0.95rem !important;
  letter-spacing: 0.3px !important; transition: all 0.2s !important;
}
.stButton > button:hover {
  background: #e2e8f0 !important;
  box-shadow: 0 4px 20px rgba(255,255,255,0.2) !important;
  transform: translateY(-1px) !important;
}
.stRadio > div {
  background: #111111; border-radius: 10px;
  padding: 0.8rem 1rem; border: 1px solid #222222; gap: 0.4rem;
}
.stRadio label { color: #f8fafc !important; font-size: 0.95rem; }
.stSelectbox > div > div {
  background: #111111 !important; color: #f8fafc !important;
  border: 1px solid #333333 !important; border-radius: 8px !important;
}
.stTextInput > div > div > input {
  background: #111111 !important; color: #f8fafc !important;
  border: 1px solid #333333 !important; border-radius: 8px !important;
}
.stProgress > div > div { background: #f8fafc !important; border-radius: 10px; }
div[data-testid="metric-container"] {
  background: #111111; border: 1px solid #222222;
  border-radius: 10px; padding: 1rem;
}
div[data-testid="metric-container"] label { color: #94a3b8 !important; }
div[data-testid="metric-container"] div { color: #f8fafc !important; font-weight: 700 !important; }
.stTabs [data-baseweb="tab"] { color: #64748b !important; font-weight: 600; }
.stTabs [aria-selected="true"] { color: #f8fafc !important; border-bottom: 2px solid #f8fafc !important; }
.stSuccess { background: #052e16 !important; border: 1px solid #166534 !important; color: #bbf7d0 !important; }
.stError   { background: #450a0a !important; border: 1px solid #991b1b !important; color: #fecaca !important; }
.stWarning { background: #1c1917 !important; border: 1px solid #78350f !important; color: #fde68a !important; }
.stInfo    { background: #0f172a !important; border: 1px solid #1e3a5f !important; color: #bae6fd !important; }
.q-card {
  background: #111111; border: 1px solid #222222;
  border-radius: 12px; padding: 1.5rem 1.8rem; margin: 1rem 0;
}
.lb-card {
  background: #111111; border-radius: 10px; padding: 1rem 1.5rem;
  margin: 0.4rem 0; border: 1px solid #1e1e1e;
}
hr { border-color: #1e1e1e !important; }
</style>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════
# 100 QUESTIONS — 5 CATEGORIES × 20 QUESTIONS
# ══════════════════════════════════════════════
QUESTION_BANK = {

  "🐍 Python Fundamentals": [
    {"q":"Which bracket is used to create a list in Python?","opts":["{ }","[ ]","( )","< >"],"ans":"[ ]","pts":10},
    {"q":"Which symbol is used to write a comment in Python?","opts":["//","#","/* */","--"],"ans":"#","pts":10},
    {"q":"Which function returns the data type of a variable?","opts":["typeof()","gettype()","type()","vartype()"],"ans":"type()","pts":10},
    {"q":"What does len([10, 20, 30, 40, 50]) return?","opts":["4","5","6","50"],"ans":"5","pts":10},
    {"q":"Which is a valid variable name in Python?","opts":["2name","my-var","my_var","my var"],"ans":"my_var","pts":10},
    {"q":"What is the output of 'Hello' * 3?","opts":["Hello3","HelloHelloHello","Error","Hello Hello Hello"],"ans":"HelloHelloHello","pts":10},
    {"q":"Which function is used to take input from the user?","opts":["scan()","readline()","input()","get()"],"ans":"input()","pts":10},
    {"q":"What does range(5) produce?","opts":["1 to 5","0 to 5","0 to 4","1 to 4"],"ans":"0 to 4","pts":10},
    {"q":"Which bracket creates a tuple in Python?","opts":["[ ]","{ }","( )","< >"],"ans":"( )","pts":10},
    {"q":"Which bracket creates a dictionary in Python?","opts":["[ ]","( )","{ }","< >"],"ans":"{ }","pts":10},
    {"q":"How do you access the last element of a list?","opts":["list[0]","list[-1]","list[last]","list.end()"],"ans":"list[-1]","pts":10},
    {"q":"Which keyword is used to define a function in Python?","opts":["function","define","def","func"],"ans":"def","pts":10},
    {"q":"What is None in Python?","opts":["0","Empty string","False","Null / no value"],"ans":"Null / no value","pts":10},
    {"q":"Which method sorts a list in-place?","opts":["list.order()","list.sort()","list.arrange()","sort(list)"],"ans":"list.sort()","pts":10},
    {"q":"What does the 'in' keyword check?","opts":["Loops only","Membership in a sequence","File import","Integer check"],"ans":"Membership in a sequence","pts":10},
    {"q":"Which keyword exits a loop immediately?","opts":["exit","stop","break","end"],"ans":"break","pts":10},
    {"q":"What does the 'pass' statement do?","opts":["Ends function","Does nothing (placeholder)","Returns None","Skips next line"],"ans":"Does nothing (placeholder)","pts":10},
    {"q":"How do you convert a string to integer in Python?","opts":["str(x)","float(x)","int(x)","num(x)"],"ans":"int(x)","pts":10},
    {"q":"Which method adds an element to the end of a list?","opts":["list.add()","list.push()","list.append()","list.insert()"],"ans":"list.append()","pts":10},
    {"q":"What is the correct way to write a for loop?","opts":["for i = 0 to 5:","for (i=0;i<5;i++):","for i in range(5):","foreach i in 5:"],"ans":"for i in range(5):","pts":10},
  ],

  "🏗️ OOP & Data Structures": [
    {"q":"What is Inheritance in OOP?","opts":["Hiding data","Child class gets properties from parent","Same method different behavior","Creating objects"],"ans":"Child class gets properties from parent","pts":15},
    {"q":"Which keyword defines a class in Python?","opts":["def","object","class","struct"],"ans":"class","pts":15},
    {"q":"How do you call the parent class __init__() in Python?","opts":["parent()","super()","base()","this()"],"ans":"super()","pts":15},
    {"q":"What is Encapsulation?","opts":["Inheriting classes","Method overriding","Protecting data by keeping it private","Creating objects"],"ans":"Protecting data by keeping it private","pts":15},
    {"q":"How do you define a private attribute in Python?","opts":["private name","_name","__name","#name"],"ans":"__name","pts":15},
    {"q":"What is Polymorphism?","opts":["Creating multiple classes","Same method behaves differently in different classes","Hiding data","Managing memory"],"ans":"Same method behaves differently in different classes","pts":15},
    {"q":"What does __init__ do in Python?","opts":["Deletes object","Called automatically when object is created","Overrides method","Deletes variable"],"ans":"Called automatically when object is created","pts":15},
    {"q":"What is Abstraction?","opts":["Hiding implementation, showing only essential features","Copying data","Inheriting class","Sharing variables"],"ans":"Hiding implementation, showing only essential features","pts":15},
    {"q":"Is multiple inheritance possible in Python?","opts":["No","Yes","Only 2 classes","Only interfaces"],"ans":"Yes","pts":15},
    {"q":"What does 'self' represent in Python?","opts":["The class itself","Current object instance","Parent class","Module"],"ans":"Current object instance","pts":15},
    {"q":"What is a Stack data structure?","opts":["First In First Out","Last In First Out","Random access","Sorted array"],"ans":"Last In First Out","pts":15},
    {"q":"What is a Queue data structure?","opts":["Last In First Out","First In First Out","Random access","Linked nodes"],"ans":"First In First Out","pts":15},
    {"q":"What is a linked list?","opts":["Array with fixed size","Nodes connected by pointers","Tree structure","Hash table"],"ans":"Nodes connected by pointers","pts":15},
    {"q":"What is the time complexity of binary search?","opts":["O(n)","O(n²)","O(log n)","O(1)"],"ans":"O(log n)","pts":15},
    {"q":"Which OOP pillar does method overriding demonstrate?","opts":["Encapsulation","Abstraction","Inheritance","Polymorphism"],"ans":"Polymorphism","pts":15},
    {"q":"What is a constructor?","opts":["Method that deletes object","Method called when object is created","Static method","Class method only"],"ans":"Method called when object is created","pts":15},
    {"q":"What does @property decorator do in Python?","opts":["Creates static method","Makes method accessible as attribute","Deletes attribute","Creates class method"],"ans":"Makes method accessible as attribute","pts":15},
    {"q":"What is a destructor in Python?","opts":["__init__","__del__","__end__","__destroy__"],"ans":"__del__","pts":15},
    {"q":"Which is NOT an OOP pillar?","opts":["Encapsulation","Compilation","Inheritance","Polymorphism"],"ans":"Compilation","pts":15},
    {"q":"What is method overloading?","opts":["Same method name with different parameters","Calling parent method","Hiding method","Deleting method"],"ans":"Same method name with different parameters","pts":15},
  ],

  "📊 Data Science & Machine Learning": [
    {"q":"What is a Pandas DataFrame?","opts":["1D array","2D tabular data structure","3D matrix","Dictionary"],"ans":"2D tabular data structure","pts":20},
    {"q":"What is Overfitting in Machine Learning?","opts":["Model works well only on training data","Model fails on all data","Model is too simple","Missing values in data"],"ans":"Model works well only on training data","pts":20},
    {"q":"What is Random Forest?","opts":["Single Decision Tree","Combination of multiple Decision Trees","Neural Network","Linear equation"],"ans":"Combination of multiple Decision Trees","pts":20},
    {"q":"What does an R² score of 1.0 mean?","opts":["Model failed","50% accurate","Perfect prediction","Negative accuracy"],"ans":"Perfect prediction","pts":20},
    {"q":"What is train_test_split used for?","opts":["Cleaning data","Splitting data into training & testing sets","Saving model","Plotting graph"],"ans":"Splitting data into training & testing sets","pts":20},
    {"q":"Which method trains a scikit-learn model?","opts":["model.train()","model.fit()","model.learn()","model.run()"],"ans":"model.fit()","pts":20},
    {"q":"What does EDA stand for?","opts":["Extra Data Analysis","Exploratory Data Analysis","Extended Data Algorithm","Exact Data Assessment"],"ans":"Exploratory Data Analysis","pts":20},
    {"q":"How do you drop missing values in Pandas?","opts":["df.remove()","df.dropna()","df.delete()","df.clean()"],"ans":"df.dropna()","pts":20},
    {"q":"How do you create a NumPy array?","opts":["np.list()","np.array()","np.create()","np.make()"],"ans":"np.array()","pts":20},
    {"q":"What is Linear Regression used for?","opts":["Classification","Clustering","Predicting continuous values","Image detection"],"ans":"Predicting continuous values","pts":20},
    {"q":"What is feature scaling?","opts":["Removing features","Normalizing feature values to a common range","Adding new features","Splitting features"],"ans":"Normalizing feature values to a common range","pts":20},
    {"q":"What is a confusion matrix?","opts":["Data visualization chart","Table showing true vs predicted classification results","Loss function","Training accuracy"],"ans":"Table showing true vs predicted classification results","pts":20},
    {"q":"Which algorithm is used for classification AND regression?","opts":["Linear Regression only","Decision Tree","KMeans","PCA"],"ans":"Decision Tree","pts":20},
    {"q":"What does RMSE stand for?","opts":["Root Mean Squared Error","Random Mean Score Evaluation","Relative Model Score Estimate","Root Model Score Error"],"ans":"Root Mean Squared Error","pts":20},
    {"q":"What is cross-validation?","opts":["Splitting data once","Evaluating model on multiple train-test splits","Cleaning data","Feature selection"],"ans":"Evaluating model on multiple train-test splits","pts":20},
    {"q":"What does Seaborn library do?","opts":["Build ML models","Statistical data visualization","Web scraping","Database connection"],"ans":"Statistical data visualization","pts":20},
    {"q":"What is a hyperparameter?","opts":["Parameter learned from data","Configuration set before training","Output variable","Feature column"],"ans":"Configuration set before training","pts":20},
    {"q":"What is the purpose of one-hot encoding?","opts":["Scale numerical data","Convert categorical data to numeric","Remove outliers","Split dataset"],"ans":"Convert categorical data to numeric","pts":20},
    {"q":"What is K-Means used for?","opts":["Classification","Regression","Clustering","Dimensionality reduction"],"ans":"Clustering","pts":20},
    {"q":"What is a correlation matrix?","opts":["Shows model accuracy","Shows relationship strength between variables","Shows data distribution","Shows missing values"],"ans":"Shows relationship strength between variables","pts":20},
  ],

  "🗄️ Database & SQL": [
    {"q":"Which SQL command retrieves data from a table?","opts":["GET","FETCH","SELECT","RETRIEVE"],"ans":"SELECT","pts":15},
    {"q":"Which SQL command creates a new table?","opts":["MAKE TABLE","CREATE TABLE","NEW TABLE","ADD TABLE"],"ans":"CREATE TABLE","pts":15},
    {"q":"What is a Primary Key?","opts":["Allows duplicates","Allows NULL","Unique and NOT NULL column","Foreign table reference"],"ans":"Unique and NOT NULL column","pts":15},
    {"q":"Which clause filters rows in SQL?","opts":["FILTER","WHERE","HAVING","IF"],"ans":"WHERE","pts":15},
    {"q":"What does JOIN do in SQL?","opts":["Deletes a table","Combines two or more tables","Adds a column","Sorts data"],"ans":"Combines two or more tables","pts":15},
    {"q":"What type of database is MongoDB?","opts":["Relational","NoSQL Document","Graph","Columnar"],"ans":"NoSQL Document","pts":15},
    {"q":"Which keyword removes duplicate rows?","opts":["UNIQUE","DISTINCT","REMOVE DUP","NO DUP"],"ans":"DISTINCT","pts":15},
    {"q":"What does COUNT(*) return?","opts":["Table size in MB","Total number of rows","Column count","Database size"],"ans":"Total number of rows","pts":15},
    {"q":"What is a Foreign Key?","opts":["Key in current table","Reference to primary key in another table","Encrypted key","Auto-generated key"],"ans":"Reference to primary key in another table","pts":15},
    {"q":"Which SQL clause sorts results?","opts":["SORT BY","ORDER BY","ARRANGE BY","GROUP BY"],"ans":"ORDER BY","pts":15},
    {"q":"What does GROUP BY do?","opts":["Sort data","Filter rows","Groups rows with same values for aggregation","Joins tables"],"ans":"Groups rows with same values for aggregation","pts":15},
    {"q":"Which SQL command adds a new row?","opts":["ADD","INSERT INTO","PUT INTO","APPEND"],"ans":"INSERT INTO","pts":15},
    {"q":"Which SQL command updates existing data?","opts":["CHANGE","MODIFY","UPDATE","EDIT"],"ans":"UPDATE","pts":15},
    {"q":"Which SQL command deletes rows?","opts":["REMOVE","ERASE","DROP","DELETE"],"ans":"DELETE","pts":15},
    {"q":"What is an INDEX in SQL?","opts":["Column alias","Data structure to speed up queries","Table join","Constraint type"],"ans":"Data structure to speed up queries","pts":15},
    {"q":"What does HAVING clause do?","opts":["Filters individual rows","Filters grouped data","Sorts data","Joins tables"],"ans":"Filters grouped data","pts":15},
    {"q":"What is a VIEW in SQL?","opts":["Physical table copy","Virtual table based on a SELECT query","Index structure","Stored procedure"],"ans":"Virtual table based on a SELECT query","pts":15},
    {"q":"Which is faster — WHERE or HAVING for row filtering?","opts":["HAVING","WHERE","Both same","Depends on database"],"ans":"WHERE","pts":15},
    {"q":"What does INNER JOIN return?","opts":["All rows from left table","All rows from right table","Only matching rows from both tables","All rows from both tables"],"ans":"Only matching rows from both tables","pts":15},
    {"q":"Which SQL command removes an entire table including structure?","opts":["DELETE","TRUNCATE","DROP","REMOVE"],"ans":"DROP","pts":15},
  ],

  "🌐 Web, Tools & Analytics": [
    {"q":"Which HTML tag creates the largest heading?","opts":["<head>","<h1>","<title>","<header>"],"ans":"<h1>","pts":10},
    {"q":"Which CSS property changes text color?","opts":["text-color","font-color","color","text-style"],"ans":"color","pts":10},
    {"q":"Which keyword(s) declare variables in JavaScript?","opts":["var/let/const","int/float/string","dim","define"],"ans":"var/let/const","pts":10},
    {"q":"Which Git command saves changes with a message?","opts":["git save","git commit","git push","git store"],"ans":"git commit","pts":10},
    {"q":"Which Streamlit function displays text?","opts":["st.print()","st.write()","st.show()","st.display()"],"ans":"st.write()","pts":10},
    {"q":"What does DAX stand for in Power BI?","opts":["Data Analysis Expressions","Data Access Extension","Dynamic Analysis Export","Database Access XML"],"ans":"Data Analysis Expressions","pts":10},
    {"q":"How do you declare a variable in PHP?","opts":["var x","int x","$x","#x"],"ans":"$x","pts":10},
    {"q":"What does API stand for?","opts":["Application Programming Interface","Application Process Integration","Automated Program Interface","Advanced Programming Index"],"ans":"Application Programming Interface","pts":10},
    {"q":"Which CSS property makes an element invisible but still takes space?","opts":["display:none","visibility:hidden","opacity:0","hidden:true"],"ans":"visibility:hidden","pts":10},
    {"q":"What does Git push do?","opts":["Download from remote","Upload local commits to remote repo","Create branch","Merge code"],"ans":"Upload local commits to remote repo","pts":10},
    {"q":"Which HTTP method is used to send data to a server?","opts":["GET","POST","FETCH","SEND"],"ans":"POST","pts":10},
    {"q":"What does HTML stand for?","opts":["HyperText Markup Language","High Text Making Language","Hyper Transfer Markup Logic","HyperText Making Links"],"ans":"HyperText Markup Language","pts":10},
    {"q":"What does CSS stand for?","opts":["Creative Style Sheets","Cascading Style Sheets","Computer Style Syntax","Creative Sheet Styling"],"ans":"Cascading Style Sheets","pts":10},
    {"q":"Which JavaScript method selects an element by ID?","opts":["document.getElement()","document.querySelector()","document.getElementById()","document.findById()"],"ans":"document.getElementById()","pts":10},
    {"q":"What is a REST API?","opts":["A database","A web service following REST architectural constraints","A Python library","A server type"],"ans":"A web service following REST architectural constraints","pts":10},
    {"q":"What is Streamlit used for?","opts":["Game development","Creating ML/Data Science web apps quickly","Database management","Mobile app development"],"ans":"Creating ML/Data Science web apps quickly","pts":10},
    {"q":"Which Power BI feature allows slicing data interactively?","opts":["Measure","Slicer","Calculated column","KPI"],"ans":"Slicer","pts":10},
    {"q":"What does localhost mean?","opts":["Internet server","Your own computer acting as server","Cloud server","Database server"],"ans":"Your own computer acting as server","pts":10},
    {"q":"Which Git command creates a new branch?","opts":["git new branch","git branch <name>","git create branch","git start branch"],"ans":"git branch <name>","pts":10},
    {"q":"What is JSON?","opts":["JavaScript Object Notation — lightweight data format","Java Server Output Notation","JavaScript Online Network","Java Standard Object Name"],"ans":"JavaScript Object Notation — lightweight data format","pts":10},
  ],
}

DIFFICULTY = {
  "🟢 Easy   (10 questions — 30s each)":  {"count": 10, "time": 30},
  "🟡 Medium (20 questions — 20s each)":  {"count": 20, "time": 20},
  "🔴 Hard   (All 100 questions — 15s)":  {"count": 100,"time": 15},
}

def grade(score, total):
    if total == 0: return "N/A","—"
    p = (score/total)*100
    if p>=90: return "S 🏆","Outstanding Performance!"
    if p>=75: return "A 🌟","Excellent Work!"
    if p>=60: return "B 👍","Good Job! Keep it up!"
    if p>=40: return "C 📚","Average. Need more practice."
    return "D 💪","Keep trying. Don't give up!"

# Session state
for k,v in {
  "pg":"home","player":"","cat":"","diff":"",
  "qs":[],"idx":0,"score":0,"correct":0,
  "results":[],"t0":None,"answered":False,"sel":None,"lb":[]
}.items():
    if k not in st.session_state: st.session_state[k]=v

# ══════════════ HOME ══════════════
if st.session_state.pg == "home":
    st.markdown("<h1 style='text-align:center;font-size:2.6rem;letter-spacing:-1px;'>🧠 Python Quiz</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center;color:#64748b;margin-bottom:1.5rem;'>100 Questions · 5 Categories · Python, OOP, ML, SQL, Web</p>", unsafe_allow_html=True)

    total = sum(len(v) for v in QUESTION_BANK.values())
    c1,c2,c3 = st.columns(3)
    c1.metric("Total Questions", total)
    c2.metric("Categories", len(QUESTION_BANK))
    c3.metric("Leaderboard", len(st.session_state.lb))
    st.markdown("---")

    name = st.text_input("Enter your name", placeholder="Type your name...", max_chars=20)
    cats = ["🎯 All Categories"] + list(QUESTION_BANK.keys())
    cat  = st.selectbox("Select Category", cats)
    diff = st.selectbox("Select Difficulty", list(DIFFICULTY.keys()))

    c1,c2 = st.columns(2)
    with c1:
        if st.button("▶  Start Quiz"):
            if not name.strip():
                st.warning("Please enter your name!")
            else:
                if cat == "🎯 All Categories":
                    all_q = [q for qs in QUESTION_BANK.values() for q in qs]
                else:
                    all_q = QUESTION_BANK[cat]
                cnt = DIFFICULTY[diff]["count"]
                picked = random.sample(all_q, min(cnt, len(all_q)))
                st.session_state.update({
                    "pg":"quiz","player":name.strip(),"cat":cat,"diff":diff,
                    "qs":picked,"idx":0,"score":0,"correct":0,
                    "results":[],"answered":False,"sel":None,"t0":time.time()
                })
                st.rerun()
    with c2:
        if st.button("🏆  View Leaderboard"):
            st.session_state.pg = "lb"; st.rerun()

    if st.session_state.lb:
        st.markdown("---")
        st.markdown("### Top Scores")
        for i,r in enumerate(sorted(st.session_state.lb,key=lambda x:x["score"],reverse=True)[:3]):
            m = ["🥇","🥈","🥉"][i]
            st.markdown(f"{m} **{r['name']}** — {r['score']} pts | {r['cat']} | Grade: {r['grade']}")

# ══════════════ QUIZ ══════════════
elif st.session_state.pg == "quiz":
    qs = st.session_state.qs
    idx= st.session_state.idx
    if idx >= len(qs): st.session_state.pg="results"; st.rerun()

    q = qs[idx]
    total_pts  = sum(x["pts"] for x in qs)
    time_limit = DIFFICULTY[st.session_state.diff]["time"]

    st.markdown(f"<p style='color:#64748b;font-size:0.85rem;'>{st.session_state.player} · {st.session_state.cat}</p>", unsafe_allow_html=True)
    c1,c2,c3,c4 = st.columns(4)
    c1.metric("Question",  f"{idx+1} / {len(qs)}")
    c2.metric("Score",     f"{st.session_state.score} pts")
    c3.metric("Correct",   f"{st.session_state.correct}")
    c4.metric("This Q",    f"{q['pts']} pts")
    st.progress(idx/len(qs))
    st.markdown("---")

    if st.session_state.t0:
        rem = max(0, time_limit - (time.time()-st.session_state.t0))
        if rem<=5:   st.error(f"⏰ {rem:.0f}s remaining!")
        elif rem<=10: st.warning(f"⏱️ {rem:.0f}s remaining")
        else:         st.info(f"⏱️ {rem:.0f}s remaining")

    st.markdown(f"<div class='q-card'><h3 style='font-size:1.05rem;line-height:1.5;'>Q{idx+1}. {q['q']}</h3></div>", unsafe_allow_html=True)

    if not st.session_state.answered:
        sel = st.radio("Choose your answer:", q["opts"], key=f"q{idx}", index=None)
        if st.button("✅  Submit Answer"):
            if sel is None: st.warning("Please select an answer!")
            else:
                elapsed = time.time() - st.session_state.t0
                correct = sel == q["ans"]
                pts = 0
                if correct:
                    pts = q["pts"] + (5 if elapsed < time_limit*0.5 else 0)
                    st.session_state.score   += pts
                    st.session_state.correct += 1
                st.session_state.results.append({"q":q["q"],"sel":sel,"ans":q["ans"],"correct":correct,"pts":pts})
                st.session_state.answered = True
                st.session_state.sel = sel
                st.rerun()
    else:
        sel = st.session_state.sel
        for opt in q["opts"]:
            if opt==q["ans"]:                          st.markdown(f"✅ **{opt}** ← Correct Answer")
            elif opt==sel and sel!=q["ans"]:           st.markdown(f"❌ ~~{opt}~~ ← Your Answer (Wrong)")
            else:                                      st.markdown(f"○ {opt}")
        if sel==q["ans"]:
            bonus = " ⚡ Speed bonus +5!" if st.session_state.results[-1]["pts"]>q["pts"] else ""
            st.success(f"Correct! +{st.session_state.results[-1]['pts']} pts{bonus}")
        else:
            st.error(f"Wrong! Correct answer: **{q['ans']}**")
        if st.button("Next Question →"):
            st.session_state.idx += 1
            st.session_state.answered = False
            st.session_state.sel = None
            st.session_state.t0 = time.time()
            st.rerun()

# ══════════════ RESULTS ══════════════
elif st.session_state.pg == "results":
    total_pts = sum(x["pts"] for x in st.session_state.qs)
    g,msg = grade(st.session_state.score, total_pts)
    pct   = int(st.session_state.score/total_pts*100) if total_pts else 0

    st.markdown("<h1 style='text-align:center;'>Quiz Complete! 🎉</h1>", unsafe_allow_html=True)
    st.markdown(f"<h3 style='text-align:center;color:#94a3b8;'>{msg}</h3>", unsafe_allow_html=True)
    st.markdown("---")

    c1,c2,c3,c4 = st.columns(4)
    c1.metric("Score",      f"{st.session_state.score} / {total_pts}")
    c2.metric("Correct",    f"{st.session_state.correct} / {len(st.session_state.qs)}")
    c3.metric("Percentage", f"{pct}%")
    c4.metric("Grade",      g)
    st.progress(pct/100)
    st.markdown("---")

    st.markdown("### Answer Review")
    for i,r in enumerate(st.session_state.results):
        icon = "✅" if r["correct"] else "❌"
        with st.expander(f"{icon} Q{i+1}: {r['q'][:60]}..."):
            st.write(f"**Your answer:** {r['sel']}")
            st.write(f"**Correct answer:** {r['ans']}")
            if r["correct"]: st.success(f"+{r['pts']} pts")
            else: st.error("Wrong!")

    entry = {"name":st.session_state.player,"score":st.session_state.score,
             "correct":st.session_state.correct,"total":len(st.session_state.qs),
             "cat":st.session_state.cat,"grade":g}
    if entry not in st.session_state.lb: st.session_state.lb.append(entry)

    st.markdown("---")
    c1,c2 = st.columns(2)
    with c1:
        if st.button("🔄  Play Again"): st.session_state.pg="home"; st.rerun()
    with c2:
        if st.button("🏆  Leaderboard"): st.session_state.pg="lb"; st.rerun()

# ══════════════ LEADERBOARD ══════════════
elif st.session_state.pg == "lb":
    st.markdown("<h1>🏆 Leaderboard</h1>", unsafe_allow_html=True)
    st.markdown("---")
    if not st.session_state.lb:
        st.info("No scores yet! Be the first to play.")
    else:
        medals=["🥇","🥈","🥉","4️⃣","5️⃣","6️⃣","7️⃣","8️⃣","9️⃣","🔟"]
        for i,r in enumerate(sorted(st.session_state.lb,key=lambda x:x["score"],reverse=True)[:10]):
            m=medals[i] if i<len(medals) else f"{i+1}."
            st.markdown(f"""
            <div class='lb-card'>
              <span style='font-size:1.4rem;'>{m}</span>
              <strong style='font-size:1.05rem;margin-left:0.5rem;'>{r['name']}</strong>
              <span style='float:right;font-weight:700;font-size:1.05rem;'>{r['score']} pts</span><br>
              <span style='color:#64748b;font-size:0.82rem;'>
                {r['correct']}/{r['total']} correct · {r['cat']} · Grade: {r['grade']}
              </span>
            </div>""", unsafe_allow_html=True)
    if st.button("← Back to Home"): st.session_state.pg="home"; st.rerun()

st.markdown("<br><p style='text-align:center;color:#374151;font-size:0.8rem;'>Antony Ruffina N | MCA — St. Joseph's College, Trichy</p>", unsafe_allow_html=True)
