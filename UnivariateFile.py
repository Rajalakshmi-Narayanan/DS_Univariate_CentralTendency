import pandas as pd
import numpy as np
class UnivariateClass():
    def Quanqual(dataset):
        Quan=[]
        Qual=[]
        for columnName in dataset.columns:
            if (dataset[columnName].dtype == 'O'):
                Qual.append(columnName)
            else:
                Quan.append(columnName)    
        return Quan,Qual

    def FreqTable(columnName,dataset):
        FreqTable = pd.DataFrame(columns=["Unique_Values","Frequency","Relative_Frequency","Cumsum"])
        FreqTable["Unique_Values"] = dataset[columnName].value_counts().index
        FreqTable["Frequency"] = dataset[columnName].value_counts().values
        FreqTable["Relative_Frequency"] = (FreqTable["Frequency"]/FreqTable["Unique_Values"].count() )
        FreqTable["Cumsum"] = FreqTable["Relative_Frequency"].cumsum()
        return FreqTable

    def CT(dataset,Quan):
            CentralTendency =pd.DataFrame(index= ["Mean","Median","Mode","InitialValue","Q1:25%","Q2:50%","Q3:75%","Q4:100%",
                              "IQR","1.5rule","Min","Max","Lesser Range","Greater Range"],columns=Quan)            
            for columnName in Quan:
                    CentralTendency[columnName] ["Mean"] = dataset[columnName].mean()
                    CentralTendency[columnName] ["Median"] = dataset[columnName].median()
                    CentralTendency[columnName] ["Mode"] = dataset[columnName].mode()[0]
                    CentralTendency[columnName] ["Initial Value"] = dataset.describe()[columnName]["min"]
                    CentralTendency[columnName] ["Q1:25%"] = dataset.describe()[columnName]["25%"]
                    CentralTendency[columnName] ["Q2:50%"] = dataset.describe()[columnName]["50%"]
                    CentralTendency[columnName] ["Q3:75%"] = dataset.describe()[columnName]["75%"]
                    CentralTendency[columnName] ["Q4:100%"] = dataset.describe()[columnName]["max"]
                    CentralTendency[columnName] ["IQR"] = CentralTendency[columnName]["Q3:75%"] - CentralTendency[columnName]["Q1:25%"]
                    CentralTendency[columnName] ["1.5rule"] = CentralTendency[columnName]["IQR"] * 1.5
                    CentralTendency[columnName] ["Min"] = dataset.describe()[columnName]["min"]
                    CentralTendency[columnName] ["Max"] = dataset.describe()[columnName] ["max"]
                    CentralTendency[columnName] ["Lesser Range"] = CentralTendency[columnName] ["Q1:25%"] - CentralTendency[columnName] ["1.5rule"]
                    CentralTendency[columnName] ["Greater Range"] = CentralTendency[columnName] ["Q3:75%"] + CentralTendency[columnName] ["1.5rule"]
                
            return CentralTendency

    def FindOutlierColumn(CentralTendency, Quan):
        Lesser = []
        Greater = []
        for columnName in Quan:
            if CentralTendency[columnName]["Min"] < CentralTendency[columnName]["Lesser Range"]:
                Lesser.append(columnName)
            if CentralTendency[columnName]["Max"] > CentralTendency[columnName]["Greater Range"]:
                Greater.append(columnName)
        return Lesser, Greater

    def ReplaceOutlier(Lesser, Greater, dataset, CentralTendency):
        for columnName in Lesser:
            dataset[columnName] [dataset[columnName] < CentralTendency[columnName]["Lesser Range"]] = CentralTendency[columnName]["Lesser Range"]
        for columnName in Greater:
            dataset[columnName] [dataset[columnName] > CentralTendency[columnName]["Greater Range"]] = CentralTendency[columnName]["Greater Range"]

        