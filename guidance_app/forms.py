from django import forms

class AptitudeQuizForm(forms.Form):
    enjoy_math = forms.BooleanField(required=False, label="Do you enjoy solving math problems?")
    interest_biology = forms.BooleanField(required=False, label="Are you interested in biology?")
    like_literature = forms.BooleanField(required=False, label="Do you like reading literature?")
    good_with_numbers = forms.BooleanField(required=False, label="Are you good with numbers and accounting?")
    enjoy_creative_writing = forms.BooleanField(required=False, label="Do you enjoy creative writing or arts?")
    curious_physics_chemistry = forms.BooleanField(required=False, label="Are you curious about physics and chemistry?")
    like_business_economics = forms.BooleanField(required=False, label="Do you like business and economics?")
    interested_social_studies = forms.BooleanField(required=False, label="Are you interested in social studies and politics?")