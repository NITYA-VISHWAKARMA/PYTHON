# WAP to fill in a letter template given below with name aand date.

letter ='''Dear <|Name|>,
Yor are selected!
<|Date|> 
'''
print(letter.replace(" <|Name|>" , "nitya").replace("<|Date|","24 September 2050"))