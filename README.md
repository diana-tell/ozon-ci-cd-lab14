# Практикалық жұмыс №14 — Ozon Study CI/CD

Бұл Ozon сайты емес, оқуға арналған жергілікті Python интернет-дүкен моделі.

## Colab немесе терминалда
```bash
python -m pip install -r requirements.txt
python -m build
python -m ruff check .
python -m pytest -q --cov=ozon_shop --cov-report=term --cov-fail-under=85
```

## GitHub Actions
`.github/workflows/ci.yml` файлы `main` тармағына push / pull request жасалғанда немесе Actions -> Run workflow кезінде іске қосылады.

Quality Gate: барлық тест PASS, Ruff қатесіз, statement coverage кемінде 85%. `deploy-demo` нақты серверге жарияламайды; тек кезең логикасын көрсетеді.

## GitHub-та репозиторий жасау
1. GitHub -> New repository -> `ozon-study-lab14`.
2. Осы ZIP ішіндегі **файлдарды** репозиторий түбіріне жүктеу (`.github/workflows/ci.yml` қоса).
3. Actions қойындысынан `Ozon Study CI (Lab 14)` іске қосылуын қарау.
4. Қате кезеңін көрсету үшін `ozon_shop/shop.py` файлында `0.9` мәнін уақытша `1.1` етіп commit жасау; бұл бірден бірнеше тесті құлатуы мүмкін. Кейін `0.9` қалпына келтіріп commit жасау.
5. Actions -> workflow run -> Artifacts бөлімінен есептерді жүктеу.

Ескерту: Colab-тағы жергілікті тексеру GitHub Actions run болғанын дәлелдемейді. Ол үшін файлдар GitHub-қа жүктелуі тиіс.
