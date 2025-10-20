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
                    panels['glass_gooshi'],
                    usecols=['brand', 'model', 'گروه', 'box', 'فعال', 'family', 'کد تنوعتنوع', 'موجودی نزد فروشنده',
                             'color', 'کد فروشنده', '(ریال)قیمت فروش'])

                df1['panel'] = 'glass_gooshi'

                frames.append(df1)
            elif key == "shahr_glass":
                df2 = pd.read_excel(
                    panels['shahr_glass'],
                    usecols=['brand', 'model', 'گروه', 'box', 'فعال', 'family', 'کد تنوع', 'موجودی نزد فروشنده',
                             'color', 'کد فروشنده', '(ریال)قیمت فروش'])

                df2['panel'] = 'shahr_glass'

                frames.append(df2)
            elif key == "ghab_gaurd":
                df3 = pd.read_excel(
                    panels['ghab_gaurd'],
                    usecols=['brand', 'model', 'گروه', 'box', 'فعال', 'family', 'کد تنوع', 'موجودی نزد فروشنده',
                             'color', 'کد فروشنده', '(ریال)قیمت فروش'])

                df3['panel'] = 'ghab_gaurd'

                frames.append(df3)
            elif key == "bank_cover":
                df4 = pd.read_excel(
                    panels['bank_cover'],
                    usecols=['brand', 'model', 'گروه', 'box', 'فعال', 'family', 'کد تنوع', 'موجودی نزد فروشنده',
                             'color', 'کد فروشنده', '(ریال)قیمت فروش'])

                df4['panel'] = 'bank_cover'

                frames.append(df4)
            elif key == "shahr_accessory":
                df5 = pd.read_excel(
                    panels['shahr_accessory'],
                    usecols=['brand', 'model', 'گروه', 'box', 'فعال', 'family', 'کد تنوع', 'موجودی نزد فروشنده',
                             'color', 'کد فروشنده', '(ریال)قیمت فروش'])

                df5['panel'] = 'shahr_accessory'

                frames.append(df5)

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
    df['seller code'] = df['کد فروشنده']
    df = df.drop(columns=['کد فروشنده'])
    df['price'] = df['(ریال)قیمت فروش']
    df = df.drop(columns=['(ریال)قیمت فروش'])

    # fill nan values
    df['seller code'].fillna('empty', inplace=True)

    # time logger
    time_importing = datetime.now() - time_start

    # state logger
    os.system('cls')
    print('Getting filters...')

    # get family list to filter by family
    family_df = pd.read_excel('Filter/filter.xlsx', usecols=['family'])
    family_df.dropna(inplace=True)
    families = family_df['family'].tolist()

    # Loop through filter families
    for family in families:

        # state logger
        os.system('cls')
        if families.count(family) == 1:
            log_family = f"Family: {family} Iteration: {families.index(family) + 1}/{len(families)}"
            print(log_family)

        # Get list models from filtered by family
        model_df = df.loc[df['family'] == family]
        models = model_df.sort_values('model')['model'].unique().tolist()

        # Create new dataframe with our customize columns
        columns_list = ['seller code', 'model']
        final_df = pd.DataFrame(columns=columns_list)

        # Get category
        cat = None

        # loop through models list

        for model in models:

            # state logger
            if models.count(model) == 1:
                os.system('cls')
                print(log_family)
                print(f"Models: {models.index(model) + 1}/{len(models)}")

            # get a data frame filter by model and family from the iteration
            model_df = df.loc[(df['model'] == model) & (df['family'] == family)]

            # get each model unique seller code to filter them and add row base on seller code
            seller_codes = model_df['seller code'].unique().tolist()

            # loop through seller code of each model
            for seller_code in seller_codes:

                # new record
                model_df = df.loc[(df['model'] == model) & (df['family'] == family) & (df['seller code'] == seller_code)]
                new_record = {'seller code': '', 'model': model}

                # filter by box
                boxes = model_df.sort_values('box')['box'].unique().tolist()

                for box in boxes:
                    # loop one time through models that are true and then models that are False
                    for i in range(2):
                        if i == 0:
                            # create a new dataframe base on sort models
                            model_df = df.loc[
                                (df['model'] == model) & (df['state'] == True) & (df['family'] == family) & (
                                            df['box'] == box) & (df['seller code'] == seller_code)]
                        else:
                            # create a new dataframe base on sort models
                            model_df = df.loc[
                                (df['model'] == model) & (df['state'] == False) & (df['family'] == family) & (
                                            df['box'] == box) & (df['seller code'] == seller_code)]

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
                                model_data = row[3]
                                if row[4]:
                                    brand_data = str(row[4]).upper()
                                else:
                                    brand_data = 'NO BRAND'
                                state_data = row[6]
                                dkpc_data = row[7]
                                category_data = row[8]
                                quantity_data = row[9]
                                color_data = row[1]
                                panel_data = row[5]
                                seller_code_data = row[10]
                                price_data = row[11]

                                # assign category for sorting columns
                                cat = category_data

                                # combine brand name with model name
                                model_data = str(brand_data) + ' ' + str(model_data)

                                # formatting data for each cell
                                box_column[
                                    'value'] += f'''({box_index} - {dkpc_data} - {price_data} - {panel_data} - {quantity_data} - {color_data})
'''
                                box_index += 1

                                # updating each row information to add by boxes
                                new_record['seller code'] = seller_code_data
                                new_record['model'] = model_data
                                if state_data:
                                    box_column['box'] = box_data
                                else:
                                    box_column['box'] = f"{box_data} Inactive"

                            new_record[box_column['box']] = box_column['value']

                final_df = final_df._append(new_record, ignore_index=True)

        # sorting columns
        final_df = utils.clean_columns_v5(final_df, cat)

        # Customize export name base on our entry
        export_name = ""
        export_name += family
        for key, value in panels.items():
            if len(value) > 8:
                if key == "glass_gooshi":
                    export_name += '_GS'
                elif key == "shahr_glass":
                    export_name += '_shahr'
                elif key == "ghab_gaurd":
                    export_name += '_resel'
                elif key == "bank_cover":
                    export_name += '_bank_cover'
                elif key == "shahr_accessory":
                    export_name += 'shahr_accessory'

        final_df.sort_values(['model'], inplace=True, kind='mergesort')

        final_df.to_excel(f'Result/{export_name}.xlsx', index=False)


    # time logger
    os.system('cls')
    print('Finish Exporting...')
    print(f"Runtime: {datetime.now() - time_start}")
    print(f"Importing Time: {time_importing}")

if __name__ == '__main__':
    main()
