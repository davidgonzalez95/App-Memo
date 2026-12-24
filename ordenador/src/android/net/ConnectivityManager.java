package android.net;

/** En el ordenador se da por hecho que hay red: mirarlo es lento y, si no la hay, la descarga falla y se reintenta otro día. */
public class ConnectivityManager {
    public NetworkInfo getActiveNetworkInfo() { return new NetworkInfo(); }
    public boolean isActiveNetworkMetered() { return false; }
}
