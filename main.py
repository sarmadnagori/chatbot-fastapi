from fastapi import FastAPI
from pydantic import BaseModel
import psycopg2
import ollama
import os
from dotenv import load_dotenv

load_dotenv()

DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_HOST = os.getenv("DB_HOST")
DB_PASSWORD = os.getenv("DB_PASSWORD")




class CHAT(BaseModel):
    text:str
    conversation_id:str


def get_conn():
    return psycopg2.connect(
        dbname=DB_NAME,
        user=DB_USER,
        host=DB_HOST,
        password=DB_PASSWORD
    )



app = FastAPI()

conn = get_conn()
cursor=conn.cursor()
cursor.execute("""CREATE TABLE IF NOT EXISTS messages(
    id SERIAL PRIMARY KEY,
    conversation_id TEXT,
    role TEXT,
    content TEXT
)
""")
conn.commit()
conn.close()

def ask_model(history):
    response= ollama.chat(
        model="llama3.2",
        messages=history

  

    )
  

    return response["message"]["content"]


@app.post("/Chatbot")
def get_message(chat:CHAT):
    history=[]
    conn = get_conn()
    cursor=conn.cursor()
    cursor.execute("SELECT role,content FROM messages WHERE conversation_id=%s ORDER BY id",(chat.conversation_id,))
    rows=cursor.fetchall()
    for row in rows:
        history.append({"role":row[0],"content":row[1]})

    history.append({"role":"user","content":chat.text})
    reply=ask_model(history)
    history.append({"role":"assistant","content":reply})
    cursor.execute("INSERT INTO messages (conversation_id, role,content) VALUES (%s, %s,%s)",(chat.conversation_id,"user",chat.text))
    cursor.execute("INSERT INTO messages (conversation_id,role, content) VALUES (%s, %s,%s)",(chat.conversation_id,"assistant",reply))
    conn.commit()
    conn.close()
    return {"reply":reply}

    
