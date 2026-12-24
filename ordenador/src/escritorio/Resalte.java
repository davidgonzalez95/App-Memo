package escritorio;

import android.graphics.*;
/** El resaltado de lo que se puede pulsar: suave al pasar el ratón y algo más al pulsar. */
public class Resalte extends android.graphics.drawable.Drawable { public int estado;
    @Override public void draw(Canvas k) { if (estado == 0) return; k.g.setColor(Canvas.col(com.memo.tarjetas.UI.oscuro ? (estado == 1 ? 0x12ffffff : 0x24ffffff) : (estado == 1 ? 0x0a000000 : 0x18000000))); k.g.fillRect(lim.left, lim.top, lim.width(), lim.height()); }
    @Override public void setAlpha(int a) { } @Override public void setColorFilter(ColorFilter f) { } @Override public int getOpacity() { return -3; } }
