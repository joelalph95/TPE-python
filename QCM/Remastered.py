import tkinter as tk
from tkinter import messagebox

class Remastered(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("QCM Malgache")
        self.geometry("700x500")
        self.resizable(False, False)

        self.questions = [
            {
                "question": "Raha manana omby roa Rakoto,ka maty firy sisa ?",
                "options": ["15", "2", "0", "5"],
                "reponse": "0"
            },
            {
                "question": "2 + 2 = ?",
                "options": ["4", "22", "8", "2"],
                "reponse": "4"
            },
            {
                "question": "Inona no tena tsara indrindra ?",
                "options": ["vary sosoa", "vary maina", "compose", "samy manana ny tiany ny olona"],
                "reponse": "samy manana ny tiany ny olona"
            }
        ]

        self.question_index = 0
        self.score = 0
        self.erreurs = []
        self.feedback_visible = False

        self.choix = tk.StringVar()
        self.choix.trace('w', self.afficher_feedback_auto)

        self.creer_interface()
        self.afficher_question()

    def creer_interface(self):
        self.lbl_question = tk.Label(self, text="", font=("Arial", 14, "bold"), wraplength=600, justify="center")
        self.lbl_question.pack(pady=30)

        self.boutons = []
        for i in range(4):
            rb = tk.Radiobutton(self, variable=self.choix, value="", font=("Arial", 12))
            rb.pack(anchor="w", padx=120, pady=4)
            self.boutons.append(rb)

        self.lbl_feedback = tk.Label(self, text="", font=("Arial", 12, "bold"), fg="green", wraplength=600, justify="center")
        self.lbl_feedback.pack(pady=15)

        self.lbl_score = tk.Label(self, text="Score: 0", font=("Arial", 11))
        self.lbl_score.pack(pady=5)

        self.btn_suivant = tk.Button(self, text="Manaraka →", font=("Arial", 14), bg="#525252", fg="white", command=self.suivant)
        self.btn_suivant.pack(pady=20)

    def afficher_question(self):
        self.feedback_visible = False
        q = self.questions[self.question_index]
        self.lbl_question.config(text=f"Fanontaniana {self.question_index + 1}/{len(self.questions)}:\n{q['question']}")
        self.choix.set("")
        self.lbl_feedback.config(text="")
        self.lbl_score.config(text=f"Score: {self.score}")
        
        for i in range(4):
            self.boutons[i].config(text=f"{chr(65+i)}) {q['options'][i]}", value=q["options"][i])

    def afficher_feedback_auto(self, *args):
        if not self.choix.get() or self.feedback_visible:
            return
        
        bonne_reponse = self.questions[self.question_index]["reponse"]
        user_reponse = self.choix.get()
        
        if user_reponse == bonne_reponse:
            self.lbl_feedback.config(text="✓ Marina ny valinao!", fg="green")
        else:
            self.lbl_feedback.config(text=f"✗ Diso ny valinao.\nMarina: {bonne_reponse}", fg="red")
        
        self.feedback_visible = True
    #-1 +1
    def suivant(self):
        if not self.choix.get():
            self.lbl_feedback.config(text=" Mifidiana aloha vao tsindrio ny Manaraka!", fg="orange")
            return

        bonne = self.questions[self.question_index]["reponse"]
        user_choix = self.choix.get()
        
        
        if user_choix == bonne:
            self.score += 1
            self.lbl_feedback.config(text=f"✓ Marina! +1 point\nScore: {self.score}", fg="green")
        else:
            self.score -= 1
            q = self.questions[self.question_index]
            self.erreurs.append(f"• {q['question']}\n  Marina: {bonne}\n  Nofidinao: {user_choix}")
            self.lbl_feedback.config(text=f"✗ Diso! -1 point\nScore: {self.score}", fg="red")
        
        self.lbl_score.config(text=f"Score: {self.score}")
        
        self.question_index += 1

        if self.question_index < len(self.questions):
            self.after(1500, self.afficher_question)
        else:
            self.after(1500, self.montrer_resultat)

    def montrer_resultat(self):
        score_max = len(self.questions)
        
        if self.score < 0:
            score_affichage = f"{self.score}/{score_max}"
        else:
            score_affichage = f"+{self.score}/{score_max}"
        
        pourcentage = (self.score / score_max) * 100
        
        msg = f"TAPITRA !\n\nScore final: {score_affichage}\n"
        
        msg += f"Pourcentage: {pourcentage:.1f}%\n\n"
        
        if self.score == score_max:
            msg += "Tena tsara be!  \n"
        elif self.score >= score_max * 0.7:
            msg += "Tsara ny fahazoanao! \n"
        elif self.score >= score_max * 0.5:
            msg += "Mety izany! \n"
        elif self.score >= 0:
            msg += "Milamina! \n"
        else:
            msg += "Mila fanazaran-tena bebe kokoa! \n"
        
        if self.erreurs:
            msg += "\nIreo diso:\n\n" + "\n".join(self.erreurs)

        if messagebox.askyesno("Valiny", msg + "\n\nTe hanandrana indray ve ianao ?"):
            self.question_index = 0
            self.score = 0
            self.erreurs = []
            self.feedback_visible = False
            self.afficher_question()
        else:
            self.destroy()