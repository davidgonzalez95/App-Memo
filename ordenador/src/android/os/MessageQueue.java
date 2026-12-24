package android.os;

public class MessageQueue { public interface IdleHandler { boolean queueIdle(); } public void addIdleHandler(IdleHandler h) { Handler.pon(() -> h.queueIdle(), 30); } }
