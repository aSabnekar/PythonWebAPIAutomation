from PythonWebAPIAutomation.framework.base_page import BasePage
import utilities.Customlogger as cL
import logging
from base.basePage import BasePage

class InsightsPage(BasePage):
    log = cL.customLogger(logging.DEBUG)

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    #Locators
    _drpDownPromptSelectConnection = "//mat-select[@id='select_connection']"
    _drpDownPromptSelectConnectionOption = "//mat-option/span"
    _drpDownPromptSelectConnectionArrow = "//div[@class='mat-mdc-select-arrow']"
    _dropdownvalues = "//div[@role='listbox']/mat-option"
    _lbl_Prompt = "//span[text()='Prompt']"
    _lbl_semantics = "//span[text()='Semantic Views']"
    _txtboxPromptInput = "//textarea[@placeholder='Enter prompt here']"

    #

    def verifyAllInsurancePrompts(self, test_data_list, test_case):
        for idx, test_data in enumerate(test_data_list):
            with test_case.subTest(f"InsurancePrompt_Row_{idx + 1}"):
                self.verifyPrompts(test_data)

    #Verfiy the Prompts is generated when user enter a prompt value and click on submit button
    # Verify the Prompts are generated when user enters a prompt value and clicks the submit button
    def verifyPrompts(self, test_data):
        self.log.info(f"Starting prompt verification for test case: {test_data['TestCaseName']}")
        self.log.info(f"Expected connection name: {test_data['ConnectionName']}")
        self.staticWait(5)
        if not self.clickOnLabel(self._lbl_Prompt):
            return

        dropdown_element = self.clickOnDropdown(self._drpDownPromptSelectConnectionArrow)
        if not dropdown_element:
            return

        if not self.selectDropdownOption(self._drpDownPromptSelectConnectionOption, test_data["ConnectionName"]):
            self.log.warning(f"Connection option '{test_data['ConnectionName']}' not found in dropdown.")

    def enterPromptInput(self,test_data_list, test_case):
        for idx, test_data in enumerate(test_data_list):
            with test_case.subTest(f"PromptInput_Row_{idx + 1}"):
                self.log.info(f"Entering prompt input for test case: {test_data['TestCaseName']}")
                prompt_input_element = self.getElement(self._txtboxPromptInput, "XPATH")
                prompt_input_element.clear()
                prompt_input_element.send_keys(test_data["PromptInput"])
                self.log.info(f"Entered prompt input: {test_data['PromptInput']}")