
def findMedianSortedArrays(num1, num2):
    
    if len(num1) > len(num2):
        num1, num2 = num2, num1

    m, n = len(num1), len(num2)
    total = m + n
    half = total // 2

    left, right = 0, m

    while left <= right:
        i = (left + right) // 2
        j = half - i

        left1 = num1[i - 1] if i > 0 else float('-inf')
        right1 = num1[i] if i < m else float('inf')
        left2 = num2[j - 1] if j > 0 else float('-inf')
        right2 = num2[j] if j < n else float('inf')

        if left1 <= right2 and left2 <= right1:
        
            if total % 2 == 0:
                return (max(left1, left2) + min(right1, right2)) / 2
            else:
                return max(left1, left2)
        elif left1 > right2:
            right = i - 1
        else:
            left = i + 1


if __name__ == "__main__":

    num1 = [1, 3, 5, 10]
    num2 = [2, 5, 6, 4, 9]

    result = findMedianSortedArrays(num1, num2)
    print("Median of the two  arrays is:", result)