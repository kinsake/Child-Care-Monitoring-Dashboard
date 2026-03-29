import pandas as pd


def load_data():
    #-----load data-----------------
    df = pd.read_csv("HHS_Unaccompanied_Alien_Children_Program.csv")

    # Clean column names (VERY IMPORTANT)
    df.columns = df.columns.str.strip()


    df['Date'] = pd.to_datetime(df['Date'])

    # --------------Sort-------------------
    df = df.sort_values("Date")

    #---convert into numeric values --------
    for col in df.columns:
        if col != 'Date':
            df[col] = pd.to_numeric(df[col].astype(str).str.replace(',', ''), errors='coerce')

    #-----------handling duplicate values---
    df = df.groupby('Date').sum()

    #----------create daily index---------------
    df = df.asfreq('D')

    #------handling missing values --
    df.interpolate(inplace=True)

    #-------renaming features---------------------
    df.rename(columns={
        'Children apprehended and placed in CBP custody': 'CBP_Apprehended',
        'Children in CBP custody': 'CBP_Custody',
        'Children transferred out of CBP custody': 'Transferred',
        'Children in HHS Care': 'HHS_Care',
        'Children discharged from HHS Care': 'Discharged'
    }, inplace=True)

    #-------------data validation------------------
    df['Invalid_Transfer'] = df['Transferred'] > df['CBP_Custody']

    df['Invalid_Discharge'] = df['Discharged'] > df['HHS_Care']


    # -------------Total system load--------------------
    df['Total_Load'] = df['CBP_Custody'] + df['HHS_Care']

    #-------------- Net intake pressure-----------------
    df['Net_Intake'] = df['Transferred'] - df['Discharged']

    #--------------- Growth rate----------------------
    df['Growth_Rate'] = df['Total_Load'].pct_change()

    #-----------Rolling averages (stress detection)---
    df['Rolling_7'] = df['Total_Load'].rolling(7).mean()
    df['Rolling_14'] = df['Total_Load'].rolling(14).mean()
    
    return df







