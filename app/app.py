from flask import Flask, render_template, request
import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.utils import load_courses, find_course, load_competencies_description, get_list_especificas
from src.utils import get_list_genericas, get_list_saberpro, get_list_abet, get_list_dimension, get_abet

app = Flask(__name__)

# Cargar los datos desde el JSON una vez al iniciar la app

courses_data = load_courses()
desdecription_data = load_competencies_description()

@app.route('/')
def index():

    # Cargar los datos del JSON

    courses = courses_data.get('cursos', [])

    # Pasar los cursos a la plantilla
    return render_template('index.html', courses=courses)

@app.route('/get_competencies', methods=['POST'])
def get_competencies():
    course_name = request.form.get('course_name')

    asignatura = next((item['Asignatura'] for item in courses_data["cursos"] if item['Codigo'] == course_name), None)

    competencies = find_course(course_name)
    courses = courses_data.get('cursos', [])

    especificas = get_list_especificas(competencies.get('especificas', []))

    genericas = get_list_genericas(competencies.get('genericas', []))


    saberpro = get_list_saberpro(competencies.get('saberpro', []))


    abet = get_list_abet(competencies.get('abet', []))

    dimension = get_list_dimension(competencies.get('dimension', []))

    if competencies:
        return render_template('competencias.html', courses=courses, course_name=asignatura,
                           especificas=especificas,
                           genericas=genericas,
                           saberpro=saberpro,
                           abet=abet,
                           dimension=dimension)
    else:
        return render_template('index.html', error="Course not found. Please try again.")

@app.route('/view_abet')
def view_abet():
    # Cargar competencias ABET completas desde el JSON
    abet = get_abet()

    return render_template(
        'abet.html',
        abet=abet
    )
    #return jsonify(abet)
    #return jsonify({
    #    "type": str(type(abet)),
    #    "data": abet
    #})


@app.route('/health')
def health():
    return "OK", 200


if __name__ == '__main__':
    app.run(debug=True)
