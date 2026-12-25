package android.os;

public class Looper { static final Looper UNO = new Looper(); public static Looper getMainLooper() { return UNO; } public static Looper myLooper() { return UNO; } public static MessageQueue myQueue() { return new MessageQueue(); } }
