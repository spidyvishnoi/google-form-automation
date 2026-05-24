
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time


# STUDENT DATA


student_data = {
    "name": "Parv Vishnoi",
    "10th_percentage": "92",
    "12th_percentage": "88",
    "roll_no": "2200320100",
    "email": "parv@example.com",
    "phone": "9876543210"
}


# GOOGLE FORM URL


FORM_URL = "https://forms.gle/Gpi3S9gfWGyqQZWo9"




field_keywords = {

    "name": [
        "name",
        "full name",
        "student name",
        "candidate name",
        "your name"
    ],

    "10th_percentage": [
        "10th percentage",
        "class 10 percentage",
        "10th marks",
        "high school percentage",
        "ssc percentage",
        "x percentage",
        "10th cgpa"
    ],

    "12th_percentage": [
        "12th percentage",
        "class 12 percentage",
        "12th marks",
        "intermediate percentage",
        "hsc percentage",
        "xii percentage",
        "12th cgpa"
    ],

    "roll_no": [
        "roll no",
        "college roll no",
        "roll number",
        "university roll number",
        "student id",
        "registration number"
    ],

    "email": [
        "email",
        "email id",
        "gmail",
        "mail id"
    ],

    "phone": [
        "phone",
        "mobile",
        "contact number",
        "phone number",
        "mobile number"
    ]
}


# OPEN CHROME

options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=options
)

driver.get(FORM_URL)

time.sleep(5)


# GET ALL QUESTIONS


questions = driver.find_elements(
    By.XPATH,
    '//div[contains(@class,"Qr7Oae")]'
)

#
# FUNCTION TO MATCH FIELD


def identify_field(question_text):

    question_text = question_text.lower()

    for field, keywords in field_keywords.items():

        for keyword in keywords:

            if keyword in question_text:
                return field

    return None

# FILL FORM


for question in questions:

    try:

        # Get Question Title
        title = question.text.lower()

        # Identify which field it is
        matched_field = identify_field(title)

        if matched_field:

            # Find Input Box
            input_box = question.find_element(
                By.XPATH,
                './/input'
            )

            # Fill Data
            input_box.send_keys(student_data[matched_field])

            print(f"Filled -> {matched_field}")

    except Exception as e:
        print("Skipping Question")

# SUBMIT FORM


time.sleep(2)

try:

    submit_button = driver.find_element(
        By.XPATH,
        '//span[text()="Submit"]'
    )

    submit_button.click()

    print("Form Submitted Successfully!")

except:
    print("Submit Button Not Found")

time.sleep(10)

driver.quit()