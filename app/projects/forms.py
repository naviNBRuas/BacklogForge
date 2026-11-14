from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField
from wtforms.validators import DataRequired, Length


class ProjectForm(FlaskForm):
    name = StringField("Nome", validators=[DataRequired(), Length(max=200)])
    description = TextAreaField("Descrição")
    private_notes = TextAreaField("Notas privadas (cifradas no banco)")
