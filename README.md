# UK regional household spending and cost exposure

**Question:** What did households spend across UK regions, and how would identical selected price shocks affect the average reported spending basket?

**Source:** [ONS Family spending workbook 3](https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/expenditure/datasets/familyspendingworkbook3expenditurebyregion), Table A33, FYE 2023–2025 pooled estimates released June 2026. 14 geographies include UK, England, 9 English regions and the 3 devolved nations. UK/England are nested aggregates and not added to regional observations.

**Analysis:** Extract weighted mean weekly household expenditure for food and non-alcoholic drinks, housing/fuel/power, transport, total spending and unweighted sample counts. Compute the three categories' share and extra cash needed under uniform 10% price increases with fixed quantities and no mix substitution. Heat from price changes and behavior would not stay fixed in reality: this is a transparent counterfactual budget sensitivity, not a forecast or observed inflation.

**Measured:** UK weekly mean spending was £622.60, and the illustrative uniform shock implies £26.97/week extra. South East reported £724.20 versus North East £505.50, not evidence that prices were higher by the same proportion.

**Limits:** Regional expenditure reflects behaviour, household composition, incomes and tenure. National CPI is not a regional price series. The housing category excludes mortgage interest, council tax and Northern Ireland rates; costs are not income adjusted. This project does not estimate regional CPI or minimum budgets.

## Reproduction

Python 3.10+. Run `python run.py` to rebuild the dashboard and summary offline from the included CSV extract. Open `index.html` in a browser. Run `python -m unittest discover -v` for unit checks. To re-fetch and re-extract pinned provider files, install `pip install -r requirements.txt` and run `python run.py --refresh`. Source URLs and SHA-256 expectations are in `run.py`; a changed provider file fails closed. Provider files themselves were not bundled. Source statistics are credited to the relevant UK government data publisher under the Open Government Licence v3.0 where applicable.
