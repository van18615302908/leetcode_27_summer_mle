class Solution(object):
    def intToRoman(self, num):
        """
        :type num: int
        :rtype: str
        """
        sym_val = {}
        sym_val.append("I",0)
        sym_val.append("V",0)
        sym_val.append("X",0)
        sym_val.append("L",0)
        sym_val.append("C",0)
        sym_val.append("D",0)
        sym_val.append("M",0)
        M_num = num // 1000
        num = num % 1000
        D_num = num // 500
        num = num % 500
        C_num = num // 100
        num = num % 100
        L_num = num // 50
        num = num % 50
        X_num = num // 10
        num = num % 10
        V_num = num // 5
        num = num % 5
        I_num = num // 1
        num = num % 1
        sym_val["M"] = M_num
        sym_val["D"] = D_num
        sym_val["C"] = C_num
        sym_val["L"] = L_num
        sym_val["X"] = X_num
        sym_val["V"] = V_num    
        sym_val["I"] = I_num
        result = ""
        for sym in ["M", "D", "C", "L", "X", "V", "I"]:
            count = sym_val[sym]
            if count > 0:
                result += sym * count
        return result