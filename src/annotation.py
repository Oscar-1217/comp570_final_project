from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.workbook.defined_name import DefinedName


TOPICS = [
    "International Trade & Economic Relations",
    "Foreign Affairs & National Security",
    "Economy, Development & Environment",
    "Domestic Politics, Governance & Leadership",
    "Social Issues & Public Safety",
    "Other",
]
SENTIMENTS = ["Positive", "Negative", "Neutral"]


def add_annotation_dropdowns(sheet):
    """Add codebook dropdowns, using a hidden range for names with commas."""
    workbook = sheet.parent
    labels_sheet = (workbook["_Labels"] if "_Labels" in workbook.sheetnames
                    else workbook.create_sheet("_Labels"))
    for row, topic in enumerate(TOPICS, start=1):
        labels_sheet.cell(row, 1, topic)
    labels_sheet.sheet_state = "hidden"
    workbook.defined_names.add(DefinedName(
        "TopicChoices", attr_text="'_Labels'!$A$1:$A$6"
    ))

    choices = {
        "topic": TOPICS,
        "sentiment": SENTIMENTS,
        "topic_final": TOPICS,
        "sentiment_final": SENTIMENTS,
    }
    for header in sheet[1]:
        if header.value not in choices:
            continue
        labels = choices[header.value]
        is_topic = header.value in ("topic", "topic_final")
        column = get_column_letter(header.column)
        for existing in list(sheet.data_validations.dataValidation):
            if f"{column}2" in existing.sqref:
                sheet.data_validations.dataValidation.remove(existing)
        validation = DataValidation(
            type="list",
            formula1="TopicChoices" if is_topic else '"' + ",".join(labels) + '"',
            allow_blank=True, showDropDown=False,
            showErrorMessage=True, errorStyle="stop",
            errorTitle="Invalid label",
            error="Choose one of: " + ", ".join(labels),
        )
        sheet.add_data_validation(validation)
        if sheet.max_row > 1:
            validation.add(f"{column}2:{column}{sheet.max_row}")
