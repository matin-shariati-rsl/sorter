import utils

import pandas as pd
from datetime import datetime
import os
import re

def main():

    # time logger
    time_start = datetime.now()

    # state logger
    os.system('cls')
    print('Reading Files...')



    # get sheets path
    panels = utils.get_files()

    # Get dataframe from the excel with columns we need and combine them
    frames = []
    for key, value in panels.items():
        if len(value) > 8:
            if key == "bank":
                df1 = pd.read_excel(
                    panels['bank'],
                    usecols=['brand', 'model', 'گروه', 'box', 'فعال', 'کد تنوع' , 'موجودی نزد فروشنده' , 'color', 'کد فروشنده'])

                df1['panel'] = 'bank'

                frames.append(df1)
            elif key == "shahr":
                df2 = pd.read_excel(
                    panels['shahr'],
                    usecols=['brand', 'model', 'گروه', 'box', 'فعال', 'کد تنوع' , 'موجودی نزد فروشنده' , 'color', 'کد فروشنده'])

                df2['panel'] = 'shahr'

                frames.append(df2)
            elif key == "resel":
                df3 = pd.read_excel(
                    panels['resel'],
                    usecols=['brand', 'model', 'گروه', 'box', 'فعال', 'کد تنوع' , 'موجودی نزد فروشنده' , 'color', 'کد فروشنده'])

                df3['panel'] = 'resel'

                frames.append(df3)
            elif key == "ertebat":
                df4 = pd.read_excel(
                    panels['ertebat'],
                    usecols=['brand', 'model', 'گروه', 'box', 'فعال', 'کد تنوع' , 'موجودی نزد فروشنده' , 'color', 'کد فروشنده'])

                df4['panel'] = 'ertebat'

                frames.append(df4)

    if frames:
        df = pd.concat(frames)
    else:
        print('Error: No file detected!')
        return

    # change persian column name to english column name
    df['state'] = df['فعال']
    df = df.drop(columns=['فعال'])
    df['dkpc'] = df['کد تنوع']
    df = df.drop(columns=['کد تنوع'])
    df['category'] = df['گروه']
    df = df.drop(columns=['گروه'])
    df['quantity'] = df['موجودی نزد فروشنده']
    df = df.drop(columns=['موجودی نزد فروشنده'])
    df['seller_code'] = df['کد فروشنده']
    df = df.drop(columns=['کد فروشنده'])

    # time logger
    time_importing = datetime.now() - time_start

    # state logger
    os.system('cls')
    print('Getting filters...')

    # get seller code list to filter by seller codes
    seller_code_df = pd.read_excel('Filter/filter.xlsx', usecols=['seller code'])
    seller_code_df.dropna(inplace=True)
    seller_codes_all = utils.get_seller_codes(df, seller_code_df)

    # Loop through seller codes and get an excel file for each seller code
    for seller_codes in seller_codes_all:

        # Create new dataframe with our customize columns
        columns_list = ['model', 'seller code']
        final_df = pd.DataFrame(columns=columns_list)

        for seller_code in seller_codes:

            # state logger
            os.system('cls')
            if seller_codes.count(seller_code) == 1:
                log_seller_code = f"Seller Code: {seller_code} Iteration: {seller_codes.index(seller_code) + 1}/{len(seller_codes)}"
                print(log_seller_code)

            # get models filter by seller code
            model_df = df[df['seller_code'] == seller_code]
            models = model_df.sort_values('model')['model'].unique().tolist()

            # Get category
            cat = None

            # loop through models
            for model in models:

                # state logger
                if models.count(model) == 1:
                    os.system('cls')
                    print(log_seller_code)
                    print(f"Models: {models.index(model) + 1}/{len(models)}")

                # new record
                new_record = {'model': model, 'seller code': seller_code}

                # filter by box
                model_df = df.loc[(df['model'] == model) & (df['seller_code'] == seller_code)]
                boxes = model_df.sort_values('box')['box'].unique().tolist()

                for box in boxes:

                    # loop one time through models that are true and then models that are False
                    for i in range(2):
                        if i == 0:
                            # create a new dataframe base on sort models
                            model_df = df.loc[(df['model'] == model) & (df['state'] == True) & (df['seller_code'] == seller_code) & (df['box'] == box)]
                        else:
                            # create a new dataframe base on sort models
                            model_df = df.loc[(df['model'] == model) & (df['state'] == False) & (df['seller_code'] == seller_code) & (df['box'] == box)]


                        # single row box information
                        box_index = 1
                        box_column = {
                            'box': '',
                            'value': ''
                        }

                        if not model_df.empty:

                            # loop through models to fetch data from each row
                            for index, row in model_df.iterrows():
                                row = row.tolist()
                                box_data = row[0]
                                model_data = row[2]
                                if row[3]:
                                    brand_data = str(row[3]).upper()
                                else:
                                    brand_data = 'NO BRAND'
                                state_data = row[5]
                                dkpc_data = row[6]
                                category_data = row[7]
                                quantity_data = row[8]
                                color_data = row[1]
                                panel_data = row[4]

                                # assign category for sorting columns
                                cat = category_data

                                # combine brand name with model name
                                model_data = str(brand_data) + ' ' + str(model_data)

                                # formatting data for each cell
                                box_column['value'] += f'''({box_index} - {dkpc_data} - {panel_data} - {quantity_data} - {color_data})
'''
                                box_index += 1

                                # updating each row information to add by boxes
                                new_record['model'] = model_data
                                if state_data:
                                    box_column['box'] = box_data
                                else:
                                    box_column['box'] = f"{box_data} Inactive"
                            new_record[box_column['box']] = box_column['value']

                final_df = final_df._append(new_record, ignore_index=True)

        # sorting columns
        final_df = utils.clean_columns_v2(final_df, cat)

        # Customize export name base on our entry
        export_name = ""
        export_name += str(seller_codes[0])
        for key, value in panels.items():
            if len(value) > 8:
                if key == "bank":
                    export_name += '_bank'
                elif key == "shahr":
                    export_name += '_shahr'
                elif key == "resel":
                    export_name += '_resel'
                elif key == "ertebat":
                    export_name += '_ertebat'

        final_df.sort_values(['model'], inplace=True, kind='mergesort')

        final_df.to_excel(f'Result/{export_name}.xlsx', index=False)

    # time logger
    os.system('cls')
    print('Finish Exporting...')
    print(f"Runtime: {datetime.now() - time_start}")
    print(f"Importing Time: {time_importing}")


if __name__ == '__main__':
    main()
