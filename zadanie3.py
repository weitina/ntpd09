import os

#ustawiam na twardo jave 8, żeby działało
os.environ["JAVA_HOME"] = r"C:\Program Files\Java\jre1.8.0_431"
os.environ.pop("SPARK_HOME", None)

from pyspark.sql import SparkSession

#inicjalizacja sesji
spark = SparkSession.builder \
    .appName("Zaliczenie_Bossa") \
    .master("local[*]") \
    .getOrCreate()

spark.sparkContext.setLogLevel("ERROR")

#zadanie
df = spark.read.csv("sprzedaz.csv", header=True, inferSchema=True)
rdd = df.rdd

#liczzenie wierszy
liczba_wierszy = rdd.count()
print(f"Liczba wszystkich rekordow: {liczba_wierszy}")

#suma wartości sprzedaży
suma_wartosci = rdd.map(lambda x: x['cena'] * x['ilosc']).sum()
print(f"Laczna wartosc sprzedazy: {suma_wartosci:.2f} PLN")

#filtrowanie
print("\nProdukty, ktorych sprzedano wiecej niz 10 sztuk:")
duzo_sztuk = rdd.filter(lambda x: x['ilosc'] > 10).collect()

for wiersz in duzo_sztuk:
    print(wiersz.asDict())

spark.stop()