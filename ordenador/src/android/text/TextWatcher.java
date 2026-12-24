package android.text;

public interface TextWatcher { void beforeTextChanged(CharSequence s, int a, int n, int d); void onTextChanged(CharSequence s, int a, int n, int d); void afterTextChanged(Editable e); }
