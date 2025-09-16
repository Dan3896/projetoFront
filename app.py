from flask import Flask, render_template, request, redirect, url_for, session
from model import Humano, Elfo, Anao, Guerreiro, Ladrao, Mago, Personagem, Heroico, Classico, Aventureiro


app = Flask(__name__)
app.secret_key = "troque-essa-chave-para-producao"

# Map string keys to model constructors
RACES = {
    "humano": Humano,
    "elfo": Elfo,
    "anao": Anao,
    
}
CLASSES = {
    "guerreiro": Guerreiro,
    "ladrao": Ladrao,
    "mago": Mago
}
STYLES = {
    "heroico": Heroico,
    "classico": Classico,
    "aventureiro": Aventureiro
}

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/create", methods=["POST"])
def create():
    nome = request.form.get("nome", "SemNome")
    estilo = request.form.get("estilo")
    raca_key = request.form.get("raca")
    classe_key = request.form.get("classe")

    # instantiate model objects
    RacaClass = RACES.get(raca_key)
    ClasseClass = CLASSES.get(classe_key)
    EstiloClass = STYLES.get(estilo)

    raca_obj = RacaClass()
    classe_obj = ClasseClass()
    personagem = EstiloClass(nome, estilo, classe_obj, raca_obj)

    # heroico needs mapping step
    if estilo == "heroico":
        valores = personagem.atribuicao_valores()  # returns list of 6 values
        # store partial state in session (simple way)
        session["temp_personagem"] = {"nome": nome, "estilo": estilo, "raca": raca_key, "classe": classe_key, "valores": valores}
        return render_template("heroico.html", valores=valores, atributos=list(personagem.atributos.valores.keys()))
    else:
        # classico / aventureiro auto assign
        personagem.atribuicao_valores()
        return render_template("ficha.html", personagem=personagem)

@app.route("/heroico", methods=["POST"])
def heroico():
    # recover temp
    temp = session.get("temp_personagem")
    if not temp:
        return redirect(url_for("index"))
    nome = temp["nome"]
    estilo = temp["estilo"]
    raca_key = temp["raca"]
    classe_key = temp["classe"]
    valores = temp["valores"]

    # build final objects
    raca_obj = RACES.get(raca_key)()
    classe_obj = CLASSES.get(classe_key)()
    personagem = Heroico(nome, estilo, classe_obj, raca_obj)

    # mapping from form: for each atributo, there is a posted value
    mapping = {}
    for atributo in personagem.atributos.valores.keys():
        val = request.form.get(atributo)
        if val is None:
            # invalid
            return "Mapa inválido", 400
        mapping[atributo] = int(val)
    # optional: validate mapping values are subset of original valores
    chosen_values = list(mapping.values())
    # basic validation: counts and membership
    ok = True
    temp_vals = valores.copy()
    for v in chosen_values:
        if v in temp_vals:
            temp_vals.remove(v)
        else:
            ok = False
            break
    if not ok:
        return "Seleção inválida. Use apenas os valores gerados.", 400

    personagem.set_heroico_mapping(mapping)
    # clean session
    session.pop("temp_personagem", None)
    return render_template("ficha.html", personagem=personagem)

if __name__ == "__main__":
    app.run(debug=True)
