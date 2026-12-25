package com.memo.tarjetas;

import android.app.ActivityManager;
import android.app.job.JobInfo;
import android.app.job.JobParameters;
import android.app.job.JobScheduler;
import android.app.job.JobService;
import android.content.ComponentName;
import android.content.Context;

/** Al salir de Memo en el móvil, lo estudiado se sube a la nube en segundo plano (Android congela enseguida las apps cerradas). */
public class TrabajoNube extends JobService {
    private static final int ID = 41;

    static void programa(Context c) {
        if (!Nube.disponible() || !Nube.conectada(c)) return;
        try {
            ((JobScheduler) c.getSystemService(Context.JOB_SCHEDULER_SERVICE)).schedule(new JobInfo.Builder(ID, new ComponentName(c, TrabajoNube.class))
                    .setRequiredNetworkType(JobInfo.NETWORK_TYPE_ANY).setMinimumLatency(500).setBackoffCriteria(60000, JobInfo.BACKOFF_POLICY_EXPONENTIAL).build());
        } catch (Exception e) { android.util.Log.e("Memo", "trabajo", e); }
    }

    private static boolean enPantalla() {
        ActivityManager.RunningAppProcessInfo i = new ActivityManager.RunningAppProcessInfo();
        ActivityManager.getMyMemoryState(i);
        return i.importance <= ActivityManager.RunningAppProcessInfo.IMPORTANCE_VISIBLE;
    }

    @Override public boolean onStartJob(final JobParameters p) {
        if (enPantalla()) return false;   // ha vuelto a Memo: ya se encarga la pantalla principal
        final Context c = getApplicationContext();
        new Thread(new Runnable() { @Override public void run() {
            boolean otra = false;
            try {
                Nube.sincroniza(c, NubePantalla.conWifi(c), null, new Nube.Permiso() { @Override public boolean ahora() { return !enPantalla() && Plataforma.aMedias <= 0; } },
                        new Nube.Avance() { @Override public void paso(String que) { } });
            } catch (Nube.Fallo e) { otra = !e.entrar; }
            catch (Throwable e) { /* al abrir Memo se sincroniza */ }
            jobFinished(p, otra);
        } }, "memo-trabajo").start();
        return true;
    }

    @Override public boolean onStopJob(JobParameters p) { return true; }
}
