/* Memo.exe: arranca el Java que va en la carpeta jre\ dentro de este mismo proceso (así la barra de tareas muestra Memo y no Java). */
#include <windows.h>
#include <shellapi.h>
#include <jni.h>

typedef jint (JNICALL *Crea)(JavaVM **, void **, void *);
static int mal(const wchar_t *s) { MessageBoxW(NULL, s, L"Memo", MB_ICONERROR); return 1; }

int WINAPI wWinMain(HINSTANCE h, HINSTANCE p, LPWSTR c, int n) {
    static wchar_t dir[32768], ruta[32768];
    int na = 0; LPWSTR *a = CommandLineToArgvW(GetCommandLineW(), &na);
    if (na > 1) GetFullPathNameW(a[1], 32768, ruta, NULL);          /* antes de cambiar de carpeta */
    GetModuleFileNameW(NULL, dir, 32768); *wcsrchr(dir, L'\\') = 0;
    if (!SetCurrentDirectoryW(dir)) return mal(L"No se puede abrir la carpeta de Memo.");
    wcscat(dir, L"\\jre\\bin"); SetDllDirectoryW(dir);              /* las DLL de Java están ahí */
    HMODULE jvm = LoadLibraryW(L"jre\\bin\\server\\jvm.dll");
    if (!jvm) return mal(L"Falta una parte de Memo. Vuelve a instalarlo.");
    Crea crea = (Crea) (void *) GetProcAddress(jvm, "JNI_CreateJavaVM");
    /* Rutas relativas a la carpeta de Memo: así da igual que el usuario de Windows tenga tildes. */
    JavaVMOption o[] = {{"-Djava.class.path=app/memo.jar;" LIBS}, {"-Dmemo.programa=."}, {"-Dorg.sqlite.lib.path=app/nativo"}, {"-Xmx1400m"}, {"-XX:+UseSerialGC"}, {"-XX:TieredStopAtLevel=4"},
        {"-Xshare:auto"}, {"-Dsun.java2d.d3d=false"}, {"-Dsun.awt.noerasebackground=true"}, {"-Duser.language=es"}, {"-Djava.net.useSystemProxies=true"}, {"-Dorg.bytedeco.javacpp.logger.debug=false"}};
    JavaVMInitArgs v = {JNI_VERSION_10, sizeof o / sizeof *o, o, JNI_TRUE};
    JavaVM *vm; JNIEnv *e;
    if (crea(&vm, (void **) &e, &v)) return mal(L"Memo no ha podido arrancar. Cierra otros programas y vuelve a probar.");
    jclass k = (*e)->FindClass(e, "escritorio/Ventana");
    if (!k) return mal(L"Falta una parte de Memo. Vuelve a instalarlo.");
    jobjectArray args = (*e)->NewObjectArray(e, na > 1, (*e)->FindClass(e, "java/lang/String"), NULL);
    if (na > 1) (*e)->SetObjectArrayElement(e, args, 0, (*e)->NewString(e, (const jchar *) ruta, (jsize) wcslen(ruta)));
    (*e)->CallStaticVoidMethod(e, k, (*e)->GetStaticMethodID(e, k, "main", "([Ljava/lang/String;)V"), args);
    if ((*e)->ExceptionCheck(e)) { (*e)->ExceptionDescribe(e); return mal(L"Memo no ha podido arrancar."); }
    (*vm)->DestroyJavaVM(vm);                                       /* espera a que se cierre la ventana */
    return 0;
}
