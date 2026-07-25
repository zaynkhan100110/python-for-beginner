



# this file conatin how to print with format function ( .format() )


variable1 = 'string1'  # just a string value assign to a variable
variable2 = 22  # just int value int assign to a variable
variable3 = 10.3  # just a int value assign to a variable
variable4 = "string2"  # just a str value assign to a variable

print ("you can still print string like this {} and int like this {} and also add strings together {} as go for int {} we can add quotation on string like this '{}' also go for int '{}' also can multiply like this string with int {} also int with float {}".format(variable1, variable3, variable1 + variable4, variable3 + variable2, variable1, variable3, variable1 * variable2, variable2 * variable3 )  ) 
# just a simple print function and inside the print function i added decorated text inside (") double quotaion mark but you can use (') single quotation mark but (') single quotation mark can be troublesome and in decorated text where i need to call a variable i just need to use ({}) curly braces and for get printout with quotation mark i used here ('') single quotation mark (since i start the string {in print function} with double quotation) to printout the result with ('') quotation mark (i.e. 'string/int') and when the line (string i want to show on screen) ends with ("0) i use format function ( .format() ) and inside format function i need add desired variable and to seperate them you need to use (,) comma and for add a stirng with another use (+) plus sign beetween the variables also same goes for int and you can use (*) asterisk to multiply int with float also stings with int
