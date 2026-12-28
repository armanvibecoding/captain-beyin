"""Fotoğraf ölçüleri: büyütülmüş dosya ve kırpılıp adı değiştirilmiş kare (yalnız standart kütüphane).

Resmi okumaz, gri piksel dizisi alır: `on-test/foto.py` diziyi ffmpeg'den, `magaza-denetim.py` Chrome'dan verir.
"""
from itertools import accumulate
from operator import mul

UZUN = 192          # kırpıntı araması için resmin uzun kenarı
BUYUK_ESIK = 0.09   # ölçüm 2026-12-28: büyütülmüş 6 kare en çok 0,061; büyütülmemiş 69 kare en az 0,113
AYNI_ESIK = 0.92   # aynı 19 çiftin 18'i 0,946 ve üstü; ayrı fotoğraf en çok 0,904
TON = 7             # 16 bölgenin ortalama parlaklık (ve varsa renk) farkı; üstündeyse aynı çekimin başka rengidir, tekrar sayılmaz
KABA = 0.8          # ilk elemede bu benzerliğe ulaşmayan yere yakından bakılmaz


def ayrinti(asil, yumusak, en, boy, kutu=32):
    """Yarıya küçültülüp geri büyütülünce en dokulu yerlerde kaybolan ayrıntının payı. Büyütülmüş dosyada kaybolacak ayrıntı yoktur.

    En keskin bölgeye bakar: arkası bulanık gerçek fotoğraf büyütülmüş sayılmaz. Doku yetersizse None."""
    pay = []
    for y in range(0, boy - kutu + 1, kutu):
        for x in range(0, en - kutu + 1, kutu):
            a, f = [], 0
            for s in range(y * en + x, (y + kutu) * en + x, en):
                p, q = asil[s:s + kutu], yumusak[s:s + kutu]
                a += p
                f += sum((m - n) ** 2 for m, n in zip(p, q))
            n = len(a)
            fark = sum(map(mul, a, a)) / n - (sum(a) / n) ** 2
            if fark > 144:
                pay.append((f / n / fark) ** 0.5)
    pay.sort()
    return pay[int(len(pay) * .97)] if len(pay) > 20 else None


class Kare:
    """Bir resmin küçük gri hâli; her dikdörtgeninin ortalaması toplam tablosundan okunur."""

    def __init__(self, gri, en, boy, renkler=()):
        self.renkler = [Kare(r, en, boy) for r in renkler]   # isteğe bağlı: kırmızı-yeşil ve mavi-yeşil farkı
        self.en, self.boy, self.t = en, boy, [[0] * (en + 1)]
        for y in range(boy):
            self.t.append([a + b for a, b in zip(self.t[-1], accumulate(gri[y * en:(y + 1) * en], initial=0))])
        self._ara = None

    def iz(self, x, y, k, n):
        """(x, y) köşeli k piksellik karenin n×n parmak izi; ortalaması 0, boyu 1. Dümdüz yerde None."""
        X, Y = [round(x + k * i / n) for i in range(n + 1)], [round(y + k * i / n) for i in range(n + 1)]
        v = []
        for j in range(n):
            u, a = self.t[Y[j]], self.t[Y[j + 1]]
            f = [a[i] - u[i] for i in X]
            h = Y[j + 1] - Y[j]
            v += [(f[i + 1] - f[i]) / (h * (X[i + 1] - X[i])) for i in range(n)]
        o = sum(v) / len(v)
        v = [i - o for i in v]
        b = sum(map(mul, v, v)) ** 0.5
        return [i / b for i in v] if b > 14 * n else None

    def ton_farki(self, x, y, k, o, ox, oy, ok, n=4):
        def ort(r, x, y, k):
            x0, y0, x1, y1 = round(x), round(y), round(x + k), round(y + k)
            return (r.t[y1][x1] - r.t[y0][x1] - r.t[y1][x0] + r.t[y0][x0]) / ((x1 - x0) * (y1 - y0))
        return sum(abs(ort(self, x + i * k / n, y + j * k / n, k / n) - ort(o, ox + i * ok / n, oy + j * ok / n, ok / n))
                   for i in range(n) for j in range(n)) / n ** 2 + sum(a.ton_farki(x, y, k, b, ox, oy, ok) for a, b in zip(self.renkler, o.renkler))

    def ara(self):
        if self._ara is None:
            self._ara, k, son = [], 28.0, min(self.en, self.boy)
            while k <= son:
                adim = k / 8
                for j in range(int((self.boy - k) / adim) + 1):
                    for i in range(int((self.en - k) / adim) + 1):
                        z = self.iz(i * adim, j * adim, k, 8)
                        if z:
                            self._ara.append((z, i * adim, j * adim, k))
                k *= 1.16
        return self._ara


def _kenar(z, n=16):
    v = [z[i + 1] - z[i] for i in range(n * n) if i % n < n - 1] + [z[i + n] - z[i] for i in range(n * n - n)]
    b = sum(map(mul, v, v)) ** 0.5
    return [i / b for i in v]


def _benzer(a, b):
    """a'nın beş penceresini b'nin her yerinde ve her boyunda arar; en iyi benzerlik 0-1."""
    k, en_iyi = min(a.en, a.boy) * .5, 0
    if k < 20:   # ince şerit: karşılaştıracak yer yok
        return 0
    for px, py in ((.5, .5), (0, 0), (1, 0), (0, 1), (1, 1)):
        x, y = (a.en - k) * (.1 + .8 * px), (a.boy - k) * (.1 + .8 * py)
        z = a.iz(x, y, k, 8)
        ince = a.iz(x, y, k, 16)
        if not z or not ince:
            continue
        for s, bx, by, bk in sorted(((sum(map(mul, z, v)), *r) for v, *r in b.ara()), reverse=True)[:3]:
            if s < KABA:
                break
            p, adim = 0, bk / 16
            while adim >= .5:   # yerini ve boyunu sıkıştır
                yeni = p
                for dk in (-adim, 0, adim):
                    for dx in (-adim, 0, adim):
                        for dy in (-adim, 0, adim):
                            X, Y, K = bx + dx, by + dy, bk + dk
                            if X >= 0 and Y >= 0 and K >= 20 and X + K <= b.en and Y + K <= b.boy:
                                v = b.iz(X, Y, K, 16)
                                q = sum(map(mul, ince, v)) if v else 0
                                if q > yeni:
                                    yeni, yer = q, (X, Y, K)
                if yeni > p:
                    p, (bx, by, bk) = yeni, yer
                else:
                    adim /= 2
            if p < .9:
                continue
            u, v = (_kenar(r.iz(*q, 16)) for r, q in ((a, (x, y, k)), (b, (bx, by, bk))))
            p = sum(map(mul, u, v))   # yerleşim benzese de kenarlar tutmuyorsa başka fotoğraftır
            if p > en_iyi and a.ton_farki(x, y, k, b, bx, by, bk) < TON:
                en_iyi = p
    return en_iyi


def benzerlik(a, b):
    ilk = _benzer(a, b)
    return ilk if ilk >= AYNI_ESIK else max(ilk, _benzer(b, a))
