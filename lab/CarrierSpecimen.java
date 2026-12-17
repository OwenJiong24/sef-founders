interface Carrier { long quote(int grams); }
class FlatCarrier implements Carrier {
    public long quote(int grams) { return 500L; }
}
class WeightCarrier implements Carrier {
    public long quote(int grams) { return 300L + 2L * grams; }
}
public class CarrierSpecimen {
    static long shipping(Carrier carrier, int grams) { return carrier.quote(grams); }
    public static void main(String[] args) {
        long flat = shipping(new FlatCarrier(), 400);
        long weight = shipping(new WeightCarrier(), 400);
        if (flat != 500 || weight != 1100) throw new AssertionError();
        System.out.println("PASS flat=" + flat + " weight=" + weight);
    }
}
