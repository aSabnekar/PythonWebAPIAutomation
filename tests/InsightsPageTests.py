import pytest
from page.HomePage import HomePage
from page.ConnectorsPage import ConnectorsPage
from page.InsightsPage import InsightsPage
from utilities.ConfigReader import get_config_value
from utilities.RunStatus import RunStatus
import unittest
from utilities.excelReader import ExcelUtils
from tests.conftest import *
from base.basePage import BasePage

@pytest.mark.usefixtures("oneTimeSetUp")
class InsightsPageTests(unittest.TestCase, BasePage):

    @pytest.fixture(autouse=True)
    def classSetUp(self):
        self.Hp = HomePage(self.driver)
        self.Cp = ConnectorsPage(self.driver)
        self.Ts = RunStatus(self.driver)
        self.Ip = InsightsPage(self.driver)

    def test_navigateToInsightsPage(self):
        self.Hp.verifyNavigatedToPage("Insights")

    # def test_verifyInsurancePrompts(self):
    #     # Read test data inside the method
    #     testDataList = ExcelUtils("tests/testdata/InsurancePrompts.xlsx","Insurance")
    #     dataList = testDataList.get_test_data()
    #     test_data = dataList[0]  # Use first row
    #
    #     print("Test Data:", test_data)
    #     self.Ip.verifyPrompts(test_data)  # Pass the row to your page method
    #
    # def test_verifyPrompts(self):
    #     testDataList = ExcelUtils("tests/testdata/InsurancePrompts.xlsx","Insurance")
    #     dataList = testDataList.get_test_data()
    #     test_data = dataList[1]  # Use first row
    #
    #     print("Test Data for Prompts:", test_data)
    #     self.Ip.verifyPrompts(test_data)

    def test_verifyInsurancePrompts(self):
        self.Hp.verifyNavigatedToPage("Insights")

        #Get the data list from the excelsheet
        test_data_list = self.getTestDataList("insurance_data_file", "insurance_sheet")

        #Get all prompt results
        self.Ip.verifyAllInsurancePrompts(test_data_list, self)

