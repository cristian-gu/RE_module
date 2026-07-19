import requests
import json

# def min_buy_offer(headers, address, city, state):
#     # headers = {'Authorization': f'Bearer {access_token}'}
#     min_offer = []

#     for i in range(len(address)):
#         recent_sale = property_search(address[i][0], city[i][0], state[i][0], headers)
#         # coreid = property_search(address[i][0], city[i][0], state[i][0], headers)
#         min_offer.append(recent_sale)    
#     return min_offer

# def property_search(address_entry, city_entry, state_entry, headers):
#     url_propsearch = f'https://property.corelogicapi.com/v2/properties/search?streetAddress={address_entry}&city={city_entry}&state={state_entry}'
#     a = requests.get(url_propsearch, headers = headers)
#     dict_propsearch_list = a.json()
#     coreid = str(dict_propsearch['items'][0]['clip'])

#     url_coreid = f'https://property.corelogicapi.com/v2/properties/{coreid}/property-detail'
#     b = requests.get(url_coreid, headers = headers)
#     dict_propdetail = b.json()
#     mort_sale = dict_propdetail['mostRecentOwnerTransfer']['items'][0]['transactionDetails']['saleAmount']
#     return coreid

def mortgage_cal(mort_sale, lp):
    r =.5
    x = r*(1 - (mort_sale/lp)) + mort_sale
    return x

    