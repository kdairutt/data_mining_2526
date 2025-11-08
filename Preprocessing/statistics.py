import math
from dataclasses import dataclass

def _ensure_series(X: list[float], name: str = 'X') -> None: #seriler boş/None mı?
    if X == None:
        raise ValueError(f"{name} None olamaz.")
    if len(X) == 0:
        raise ValueError(f"{name} Eleman sayısı 0 olamaz.")

def _validate_equality(X: list[float], Y: list[float]) -> None: #serilerin büyüklüğü eşit mi?
    _ensure_series(X)
    _ensure_series(Y, 'Y')
    if len(X) != len(Y): 
        raise ValueError("Veri setleri eşit büyüklükte değil.")

def _mean(X: list[float]) -> float: #ortalama.
    _ensure_series(X)
    return sum(X) / len(X)

def _variance(X: list[float], ddof: int = 1) -> float: #varyans.
    _ensure_series(X)
    meanX = _mean(X)
    variance = (sum(((x - meanX) ** 2 for x in X))) / (len(X) - ddof)
    return variance

def _std_dev(X: list[float], ddof: int = 1) -> float: #standart sapma.
    standard_deviation = math.sqrt(_variance(X, ddof=ddof))
    return standard_deviation

def _covariance(X: list[float], Y: list[float], ddof: int = 1) -> float: #kovaryans.
    _validate_equality(X, Y)
    meanX, meanY = _mean(X), _mean(Y)
    covariance = sum((a - meanX) * (b - meanY) for a, b in zip(X, Y)) / (len(X) - ddof)
    return covariance

def _correlation(X: list[float], Y: list[float], ddof: int = 1) -> float: #iki seri arası korelasyon.
    sx = _std_dev(X)
    sy = _std_dev(Y)
    if sx == 0 or sy == 0:
        raise ZeroDivisionError("Standart sapma 0 iken korelasyon tanımsızdır.")
    cov = _covariance(X, Y)
    return cov / (sx * sy)

def _show_basics(a: 'Stats') -> None:
    print(f"Ortalama: {a.mean():.2f}")
    print(f"Varyans: {a.variance():.2f}")
    print(f"Standart sapma: {a.std_dev():.2f}")

@dataclass(frozen=True)
class Stats:
    data: list[float]
    def __post_init__(self):
        if self.data is None or len(self.data) == 0:
            raise ValueError("Veri seti boş olamaz.")

    def mean(self) -> float:
        return _mean(self.data)
    
    def variance(self, ddof: int = 1) -> float:
        return _variance(self.data, ddof=ddof)
    
    def std_dev(self, ddof: int = 1) -> float:
        return _std_dev(self.data, ddof=ddof)
    
    def covariance(self, other: 'Stats', ddof: int = 1) -> float:
        return _covariance(self.data, other.data, ddof=ddof)
    
    def correlation(self, other: 'Stats', ddof: int = 1) -> float:
        return _correlation(self.data, other.data, ddof=ddof)

    def show_basics(self) -> None:
        _show_basics(self)

    
def main():
    print("Bilgilendirme: kovaryans ve korelasyon hesaplamaları için girilecek listelerin büyüklükleri eşit olmalıdır.")
    #series_1 = list(input("Birinci listenizi giriniz: "))
    #series_2 = list(input("İkinci listenizi giriniz: "))
    #series_1 = [14.2, 16.4, 11.9, 15.2, 18.5, 22.1, 19.4, 25.1, 23.4, 18.1, 22.6, 17.2]
    #series_2 = [215, 325, 185, 332, 406, 522, 412, 614, 544, 421, 445, 408]
    series_1 = [1, 16, 20, 5, 38, 80]
    series_2 = [35, 400, 680, 162, 1304, 2732]
    a = Stats(series_1)
    b = Stats(series_2)
    
    print("----------")
    print("-Birinci Veri Setine Ait İstatistiksel Bilgiler-")
    a.show_basics()
    print("----------")
    print("-İkinci Veri Setine Ait İstatistiksel Bilgiler-")
    b.show_basics()
    print("-----------")
    print(f"İki Veri Setinin Kovaryans Değeri: {a.covariance(b):.2f}")
    print(f"İki Veri Setinin Korelasyon Katsayısı: {a.correlation(b):.3f}")        

if __name__ == "__main__":
    main()
