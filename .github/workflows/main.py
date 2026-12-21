import os
from jnius import autoclass
from kivy.app import App
from kivy.uix.widget import Widget
from kivy.clock import Clock
from android.runnable import run_on_ui_thread

PythonActivity = autoclass("org.kivy.android.PythonActivity")
WebView = autoclass("android.webkit.WebView")
WebViewClient = autoclass("android.webkit.WebViewClient")
WebChromeClient = autoclass("android.webkit.WebChromeClient")
View = autoclass("android.view.View")
LayoutParams = autoclass("android.view.ViewGroup$LayoutParams")
ActivityInfo = autoclass("android.content.pm.ActivityInfo")


class NexoTVApp(App):
    def build(self):
        Clock.schedule_once(self.iniciar_webview, 0.2)
        return Widget()

    @run_on_ui_thread
    def iniciar_webview(self, *args):
        activity = PythonActivity.mActivity
        activity.setRequestedOrientation(ActivityInfo.SCREEN_ORIENTATION_SENSOR_LANDSCAPE)

        decor_view = activity.getWindow().getDecorView()
        decor_view.setSystemUiVisibility(
            View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY
            | View.SYSTEM_UI_FLAG_FULLSCREEN
            | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION
            | View.SYSTEM_UI_FLAG_LAYOUT_STABLE
            | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION
            | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN
        )

        webview = WebView(activity)
        settings = webview.getSettings()
        settings.setJavaScriptEnabled(True)
        settings.setDomStorageEnabled(True)
        settings.setMediaPlaybackRequiresUserGesture(False)
        settings.setAllowFileAccess(True)
        settings.setAllowContentAccess(True)
        settings.setLoadWithOverviewMode(True)
        settings.setUseWideViewPort(True)

        webview.setBackgroundColor(0xFF171928)
        webview.setWebViewClient(WebViewClient())
        webview.setWebChromeClient(WebChromeClient())
        webview.setFocusable(True)
        webview.setFocusableInTouchMode(True)

        local_path = os.path.abspath("nexo_tv.html")
        webview.loadUrl("file://" + local_path if os.path.exists(local_path) else "file:///android_asset/nexo_tv.html")

        params = LayoutParams(LayoutParams.MATCH_PARENT, LayoutParams.MATCH_PARENT)
        activity.setContentView(webview, params)
        webview.requestFocus()


if __name__ == "__main__":
    NexoTVApp().run()
