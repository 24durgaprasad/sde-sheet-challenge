matrix = [[1,1,1],[1,0,1],[1,1,1]]

rows = len(matrix) 
# taking row 
cols = len(matrix[0])
# taking column

first_row_zero = False
first_col_zero = False

#check first row is zero or not
for c in range(cols):
    if matrix[0][c] == 0:
        first_row_zero = True

#check first column is zero or not
for r in range(rows):
    if matrix[r][0] == 0:
        first_col_zero = True

#marking first row and first column as zero when we found the zero position in the matriz  
for row in range(rows):
    for col in range(cols):
        if matrix[row][col] == 0:
            matrix[0][col] = 0
            matrix[row][0] = 0

#making remaing cols and row other first as zeros 
for i in range(1,rows):
    for j in range(1,cols):
        if matrix[0][j] == 0 or matrix[i][0] == 0:
            matrix[i][j] = 0
            
#making first row zero
for col in range(cols):
 if first_row_zero  == True:
    matrix[0][col] = 0

#making first col zero
for row in range(rows):
    if first_col_zero == True:
        matrix[row][0] = 0  


print(matrix)       


          

