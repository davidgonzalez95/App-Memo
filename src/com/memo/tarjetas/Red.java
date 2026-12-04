package com.memo.tarjetas;

/** Pocos hilos de red en segundo plano, con pausa global si el servidor pide calma (429/503). */
final class Red {
    static final java.util.concurrent.ThreadPoolExecutor POOL = new java.util.concurrent.ThreadPoolExecutor(
            2, 2, 30, java.util.concurrent.TimeUnit.SECONDS,
            new java.util.concurrent.LinkedBlockingQueue<Runnable>(24),
            new java.util.concurrent.ThreadFactory() {
                @Override public Thread newThread(final Runnable r) {
                    Thread t = new Thread(new Runnable() { @Override public void run() {
                        android.os.Process.setThreadPriority(android.os.Process.THREAD_PRIORITY_BACKGROUND); r.run(); } }, "memo-red");
                    t.setDaemon(true);
                    return t;
                }
            }, new java.util.concurrent.ThreadPoolExecutor.DiscardOldestPolicy());
    static { POOL.allowCoreThreadTimeOut(true); }
    static volatile long hasta;

    static void pausa(String retryAfter) {
        long s = 60;
        try { if (retryAfter != null) s = Long.parseLong(retryAfter.trim()); } catch (Exception e) { /* 60 s */ }
        hasta = System.currentTimeMillis() + Math.min(120, Math.max(5, s)) * 1000;
    }

    static boolean enPausa() { return System.currentTimeMillis() < hasta; }
}
