public class CancelSpecimen {
    record Order(String buyerId, boolean shipped, long paidAtSeconds) {}
    static boolean canCancel(Order order, String actorId, long nowSeconds) {
        if (!order.buyerId().equals(actorId)) return false;
        if (order.shipped()) return false;
        long elapsed = nowSeconds - order.paidAtSeconds();
        return elapsed >= 0 && elapsed <= 172800L;
    }
    public static void main(String[] args) {
        Order fresh = new Order("B1", false, 1000000);
        if (!canCancel(fresh,"B1",1172800) || canCancel(fresh,"B1",1172801)
            || canCancel(fresh,"B2",1000000) || canCancel(fresh,"B1",999999)
            || canCancel(new Order("B1",true,1000000),"B1",1000001)) throw new AssertionError();
        System.out.println("PASS boundary, owner, shipped, negative elapsed");
    }
}
