class QuanLyYeuCau:
    def __init__(self):
        self.ds_yeu_cau = []
        self._lich_su = []
        self._lam_lai = []

    def them_yeu_cau(self, ma):
        self.ds_yeu_cau.append(ma)
        self._lich_su.append(("them", ma))
        self._lam_lai.clear()
        return True

    def xoa_yeu_cau(self, ma):
        if ma not in self.ds_yeu_cau:
            return False
        vi_tri = self.ds_yeu_cau.index(ma)
        self.ds_yeu_cau.pop(vi_tri)
        self._lich_su.append(("xoa", ma, vi_tri))
        self._lam_lai.clear()
        return True

    def hoan_tac(self):
        if not self._lich_su:
            return None
        thao_tac = self._lich_su.pop()
        if thao_tac[0] == "them":
            ma = thao_tac[1]
            self.ds_yeu_cau.pop()
        else:
            ma = thao_tac[1]
            vi_tri = thao_tac[2]
            self.ds_yeu_cau.insert(vi_tri, ma)
        self._lam_lai.append(thao_tac)
        return ma

    def lam_lai(self):
        if not self._lam_lai:
            return None
        thao_tac = self._lam_lai.pop()
        if thao_tac[0] == "them":
            ma = thao_tac[1]
            self.ds_yeu_cau.append(ma)
        else:
            ma = thao_tac[1]
            vi_tri = thao_tac[2]
            self.ds_yeu_cau.pop(vi_tri)
        self._lich_su.append(thao_tac)
        return ma