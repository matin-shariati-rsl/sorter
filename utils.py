import os

import numpy
import pandas as pd
import re
from numpy import nan


def get_files():
    os.makedirs('Result', exist_ok=True)
    os.makedirs('Filter', exist_ok=True)
    os.makedirs('Sheets', exist_ok=True)
    files_name = os.listdir('Sheets')
    panels = {
        'glass_gooshi': 'Sheets/',
        'shahr_glass': 'Sheets/',
        'ghab_gaurd': 'Sheets/',
        'bank_cover': 'Sheets/',
        'shahr_accessory': 'Sheets/'
    }

    for name in files_name:
        if '135090' in name.split('_'):
            panels['glass_gooshi'] += name
        elif '758540' in name.split('_'):
            panels['shahr_glass'] += name
        elif '203490' in name.split('_'):
            panels['ghab_gaurd'] += name
        elif '910600' in name.split('_'):
            panels['bank_cover'] += name
        elif '1515580' in name.split('_'):
            panels['shahr_accessory'] += name

    return panels


def clean_columns(df, cat):
    columns = df.columns.tolist()
    columns.remove('sort code')
    columns.remove('seller code')
    columns.remove('model')
    columns.sort()

    if cat == "کیف و کاور گوشی":
        priority_list_active = ['قاب تک', 'قاب ناب', 'گارد کیس', 'شهر گلس', 'شهرگلس', 'هورس', 'لایونکس']
        priority_list_inactive = []
        final_priority = []
        for i in priority_list_active:
            priority_list_inactive.append(i + ' Inactive')

        for i in range(len(priority_list_active)):
            if priority_list_active[i] in columns:
                final_priority.append(priority_list_active[i])
                columns.remove(priority_list_active[i])
            if priority_list_inactive[i] in columns:
                final_priority.append(priority_list_inactive[i])
                columns.remove(priority_list_inactive[i])

    else:
        priority_list_active = ['گلس استار', 'استار', 'شهرگلس', 'شهر گلس', 'هورس', 'تراستکتور', 'لایونکس', 'ژینوس']
        priority_list_inactive = []
        final_priority = []
        for i in priority_list_active:
            priority_list_inactive.append(i + ' Inactive')

        for i in range(len(priority_list_active)):
            if priority_list_active[i] in columns:
                final_priority.append(priority_list_active[i])
                columns.remove(priority_list_active[i])
            if priority_list_inactive[i] in columns:
                final_priority.append(priority_list_inactive[i])
                columns.remove(priority_list_inactive[i])

    columns = ['sort code', 'seller code', 'model'] + final_priority + columns

    new_df = pd.DataFrame(columns=columns)
    for column in columns:
        new_df[column] = df[column]
    return new_df


def clean_columns_v3(df, cat):
    columns = df.columns.tolist()
    columns.remove('seller code')
    columns.remove('model')
    columns.sort()

    if cat == "کیف و کاور گوشی":
        priority_list_active = ['قاب تک', 'قاب ناب', 'گارد کیس', 'شهر گلس', 'شهرگلس', 'هورس', 'لایونکس']
        priority_list_inactive = []
        final_priority = []
        for i in priority_list_active:
            priority_list_inactive.append(i + ' Inactive')

        for i in range(len(priority_list_active)):
            if priority_list_active[i] in columns:
                final_priority.append(priority_list_active[i])
                columns.remove(priority_list_active[i])
            if priority_list_inactive[i] in columns:
                final_priority.append(priority_list_inactive[i])
                columns.remove(priority_list_inactive[i])

    else:
        priority_list_active = ['گلس استار', 'استار', 'شهرگلس', 'شهر گلس', 'هورس', 'تراستکتور', 'لایونکس', 'ژینوس']
        priority_list_inactive = []
        final_priority = []
        for i in priority_list_active:
            priority_list_inactive.append(i + ' Inactive')

        for i in range(len(priority_list_active)):
            if priority_list_active[i] in columns:
                final_priority.append(priority_list_active[i])
                columns.remove(priority_list_active[i])
            if priority_list_inactive[i] in columns:
                final_priority.append(priority_list_inactive[i])
                columns.remove(priority_list_inactive[i])

    columns = ['seller code', 'model'] + final_priority + columns

    new_df = pd.DataFrame(columns=columns)
    for column in columns:
        new_df[column] = df[column]
    return new_df



def clean_columns_v5(df, cat):
    columns = df.columns.tolist()
    columns.remove('seller code')
    columns.remove('model')
    columns.sort()

    if cat == "کیف و کاور گوشی":
        priority_list_active = ['قاب تک', 'قاب گارد', 'گارد کیس', 'قاب ناب']
        priority_list_inactive = []
        final_priority = []
        for i in priority_list_active:
            priority_list_inactive.append(i + ' Inactive')

        for i in range(len(priority_list_active)):
            if priority_list_active[i] in columns:
                final_priority.append(priority_list_active[i])
                columns.remove(priority_list_active[i])
            if priority_list_inactive[i] in columns:
                final_priority.append(priority_list_inactive[i])
                columns.remove(priority_list_inactive[i])

    else:
        priority_list_active = ['گلس استار', 'استار', 'تراستکتور', 'شهرگلس', 'شهر گلس', 'هورس', 'لایونکس', 'ژینوس']
        priority_list_inactive = []
        final_priority = []
        for i in priority_list_active:
            priority_list_inactive.append(i + ' Inactive')

        for i in range(len(priority_list_active)):
            if priority_list_active[i] in columns:
                final_priority.append(priority_list_active[i])
                columns.remove(priority_list_active[i])
            if priority_list_inactive[i] in columns:
                final_priority.append(priority_list_inactive[i])
                columns.remove(priority_list_inactive[i])

    columns = ['seller code', 'model'] + final_priority + columns

    new_df = pd.DataFrame(columns=columns)
    for column in columns:
        new_df[column] = df[column]
    return new_df


def clean_columns_v2(df, cat):
    columns = df.columns.tolist()
    columns.remove('seller code')
    columns.remove('model')
    columns.sort()

    if cat == "کیف و کاور گوشی":
        priority_list_active = ['قاب تک', 'قاب ناب', 'گارد کیس', 'شهر گلس', 'شهرگلس', 'هورس', 'لایونکس']
        priority_list_inactive = []
        final_priority = []
        for i in priority_list_active:
            priority_list_inactive.append(i + ' Inactive')

        for i in range(len(priority_list_active)):
            if priority_list_active[i] in columns:
                final_priority.append(priority_list_active[i])
                columns.remove(priority_list_active[i])
            if priority_list_inactive[i] in columns:
                final_priority.append(priority_list_inactive[i])
                columns.remove(priority_list_inactive[i])

    else:
        priority_list_active = ['گلس استار', 'استار', 'شهرگلس', 'شهر گلس', 'هورس', 'تراستکتور', 'لایونکس', 'ژینوس']
        priority_list_inactive = []
        final_priority = []
        for i in priority_list_active:
            priority_list_inactive.append(i + ' Inactive')

        for i in range(len(priority_list_active)):
            if priority_list_active[i] in columns:
                final_priority.append(priority_list_active[i])
                columns.remove(priority_list_active[i])
            if priority_list_inactive[i] in columns:
                final_priority.append(priority_list_inactive[i])
                columns.remove(priority_list_inactive[i])

    columns = ['model', 'seller code'] + final_priority + columns

    new_df = pd.DataFrame(columns=columns)
    for column in columns:
        new_df[column] = df[column]
    return new_df


def clean_columns_v4(df, cat):
    columns = df.columns.tolist()
    columns.remove('model')
    columns.sort()

    if cat == "کیف و کاور گوشی":
        priority_list_active = ['قاب تک', 'قاب ناب', 'گارد کیس', 'شهر گلس', 'شهرگلس', 'هورس', 'لایونکس']
        priority_list_inactive = []
        final_priority = []
        for i in priority_list_active:
            priority_list_inactive.append(i + ' Inactive')

        for i in range(len(priority_list_active)):
            if priority_list_active[i] in columns:
                final_priority.append(priority_list_active[i])
                columns.remove(priority_list_active[i])
            if priority_list_inactive[i] in columns:
                final_priority.append(priority_list_inactive[i])
                columns.remove(priority_list_inactive[i])

    else:
        priority_list_active = ['گلس استار', 'استار', 'شهرگلس', 'شهر گلس', 'هورس', 'تراستکتور', 'لایونکس', 'ژینوس']
        priority_list_inactive = []
        final_priority = []
        for i in priority_list_active:
            priority_list_inactive.append(i + ' Inactive')

        for i in range(len(priority_list_active)):
            if priority_list_active[i] in columns:
                final_priority.append(priority_list_active[i])
                columns.remove(priority_list_active[i])
            if priority_list_inactive[i] in columns:
                final_priority.append(priority_list_inactive[i])
                columns.remove(priority_list_inactive[i])

    columns = ['model'] + final_priority + columns

    new_df = pd.DataFrame(columns=columns)
    for column in columns:
        new_df[column] = df[column]
    return new_df


def get_seller_codes(df, filter_df):
    new_list = []
    seller_codes_filter = filter_df['seller code'].tolist()
    df.dropna(inplace=True)
    seller_codes = df['seller_code'].tolist()
    for seller_code in seller_codes_filter:
        temp_list = [seller_code]
        for sc in seller_codes:
            if type(sc) != int:
                codes = re.findall(r'\d+', str(sc))
                for cd in codes:
                    if seller_code == int(cd):
                        if temp_list.count(sc) == 0:
                            temp_list.append(sc)
        new_list.append(temp_list)
    return new_list
