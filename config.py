from guardrails import Guard
from guardrails.hub import RegexMatch
from guardrails.hub import ToxicLanguage


name_case = Guard(
    name='name-case',
    description='Checks that a string is in Title Case format.'
).use(
    RegexMatch(regex="^(?:[A-Z][^\\s]*\\s?)+$")
)

toxic_lang = Guard(
    name='toxic-language',
    description='Checks if the input contains the toxic language'
).use(
    ToxicLanguage(on_fail="exception")
)
