"""Apply R7 candidate preference changes to exact existing Kombos source; no refs or files changed."""
def changes(head,current,replace_once):
    files={}
    def edit(path, old, new):
        data=files.get(path)
        if data is None: data=current(head,path)
        files[path]=replace_once(data,old.encode(),new.encode(),path)
    store='Services/SettingsStore.cs'
    edit(store,'        public bool StartMinimized { get; set; } = false;', '''        public bool StartMinimized { get; set; } = false;
        public string IntroMode { get; set; } = "never";
        public bool IntroAttempted { get; set; }
        internal static string NormalizeIntroMode(string? mode) => mode is "once" or "always" ? mode : "never";
        internal static bool ShouldShowIntro(string? mode, bool attempted, bool minimized) =>
            !minimized && (mode == "always" || mode == "once" && !attempted);''')
    edit(store,'                        return settings;','                        settings.IntroMode = AppSettings.NormalizeIntroMode(settings.IntroMode);\n                        return settings;')
    edit(store,'''            try { SaveTo(FilePath, settings); }
            catch { /* preserve previous complete settings on write failure */ }''','''            TrySave(settings);
        }

        internal static bool TrySave(AppSettings settings)
        {
            try { SaveTo(FilePath, settings); return true; }
            catch { return false; /* preserve previous complete settings on write failure */ }''')
    main='MainWindow.xaml.cs'
    edit(main,'        internal bool _startMinimized = false;','''        internal bool _startMinimized = false;
        internal string _introMode = "never";
        private bool _introAttempted, _introStartupHandled;
        internal bool TrySetIntroMode(string mode)
        {
            mode=AppSettings.NormalizeIntroMode(mode);
            if(mode==_introMode)return true;
            var oldMode=_introMode;var oldAttempt=_introAttempted;
            _introMode=mode;if(mode=="once")_introAttempted=false;
            if(TrySaveSettings())return true;
            _introMode=oldMode;_introAttempted=oldAttempt;return false;
        }
        internal void ShowIntroPreview(Window owner)
        {
            if(!owner.IsVisible)return;
            var language=L.Current switch{Lang.EL=>"greek",Lang.FR=>"french",Lang.DE=>"german",_=>"english"};
            try
            {
                var intro=new IntroWindow(language,reportProcessExit:false){Owner=owner,Topmost=false,WindowStartupLocation=WindowStartupLocation.CenterOwner};
                intro.ShowDialog();
            }
            catch(Exception){/* intro must never prevent access to the application */}
        }
        private void OfferStartupIntro()
        {
            if(_introStartupHandled)return;_introStartupHandled=true;
            if(!IsVisible||!AppSettings.ShouldShowIntro(_introMode,_introAttempted,_startMinimized))return;
            if(_introMode=="once")
            {
                _introAttempted=true;
                if(!TrySaveSettings()){_introAttempted=false;return;}
            }
            ShowIntroPreview(this);
        }''')
    edit(main,'            _startMinimized = settings.StartMinimized;','            _startMinimized = settings.StartMinimized;\n            _introMode=AppSettings.NormalizeIntroMode(settings.IntroMode);_introAttempted=settings.IntroAttempted;')
    edit(main,'''        internal void SaveSettings()
        {
            SettingsStore.Save(new Services.AppSettings''','''        internal void SaveSettings() => TrySaveSettings();
        private bool TrySaveSettings()
        {
            return SettingsStore.TrySave(new Services.AppSettings''')
    edit(main,'                StartMinimized = _startMinimized,','                StartMinimized = _startMinimized,\n                IntroMode = _introMode, IntroAttempted = _introAttempted,')
    edit(main,'            scaleY.Completed += (s, ev) => SplashOverlay.Visibility = Visibility.Collapsed;','            scaleY.Completed += (s, ev) => { SplashOverlay.Visibility = Visibility.Collapsed; OfferStartupIntro(); };')
    edit(main,'            RunSplashAnimation();','''            if(!SystemParameters.ClientAreaAnimation||SystemParameters.HighContrast)
            {SplashOverlay.Visibility=Visibility.Collapsed;OfferStartupIntro();return;}
            RunSplashAnimation();''')
    edit(main,'                OfferSuiteOnce();','                OfferStartupIntro();\n                OfferSuiteOnce();')
    xaml='SettingsWindow.xaml'
    edit(xaml,'                        <CheckBox x:Name="SoundOnReplyCheckBox"','''                        <TextBlock x:Name="IntroLabel" Foreground="{DynamicResource InkBrush}" Margin="0,6,0,4" TextWrapping="Wrap"/>
                        <ComboBox x:Name="IntroModePicker" AutomationProperties.AutomationId="settings.intro-mode" SelectionChanged="IntroModeChanged" Margin="0,0,0,6"/>
                        <Button x:Name="IntroPreviewButton" AutomationProperties.AutomationId="settings.intro-preview" Click="IntroPreviewClicked" HorizontalAlignment="Left" Padding="8,4"/>
                        <TextBlock x:Name="IntroStatus" AutomationProperties.LiveSetting="Polite" Foreground="{DynamicResource InkSoftBrush}" TextWrapping="Wrap" Margin="0,0,0,10"/>
                        <CheckBox x:Name="SoundOnReplyCheckBox"''')
    cs='SettingsWindow.xaml.cs'
    edit(cs,'        private readonly MainWindow _owner;','''        private readonly MainWindow _owner;
        private bool _syncIntro;
        private void ApplyIntroTexts()
        {
            _syncIntro=true;
            try
            {
                IntroLabel.Text=L.PickToolText("Εισαγωγή εφαρμογής","Application introduction","Introduction de l’application","Anwendungseinführung");
                System.Windows.Automation.AutomationProperties.SetName(IntroModePicker,IntroLabel.Text);
                IntroModePicker.ItemsSource=new[]{L.PickToolText("Ποτέ","Never","Jamais","Nie"),L.PickToolText("Μία φορά","Once","Une fois","Einmal"),L.PickToolText("Πάντα","Always","Toujours","Immer")};
                IntroModePicker.SelectedIndex=_owner._introMode switch{"once"=>1,"always"=>2,_=>0};
                IntroPreviewButton.Content=L.PickToolText("Προεπισκόπηση εισαγωγής","Preview introduction","Aperçu de l’introduction","Einführung ansehen");
            }
            finally{_syncIntro=false;}
        }
        private void IntroModeChanged(object sender,SelectionChangedEventArgs e)
        {
            if(_syncIntro||_owner is null||IntroModePicker.SelectedIndex<0)return;
            var mode=IntroModePicker.SelectedIndex switch{1=>"once",2=>"always",_=>"never"};
            if(_owner.TrySetIntroMode(mode)){IntroStatus.Text="";return;}
            ApplyIntroTexts();
            IntroStatus.Text=L.PickToolText("Η επιλογή δεν αποθηκεύτηκε.","Preference was not saved.","Préférence non enregistrée.","Einstellung nicht gespeichert.");
        }
        private void IntroPreviewClicked(object sender,RoutedEventArgs e)=>_owner.ShowIntroPreview(this);''')
    edit(cs,'            SoundOnReplyCheckBox.Content = L.SoundOnReplyLabel;','            SoundOnReplyCheckBox.Content = L.SoundOnReplyLabel;\n            ApplyIntroTexts();')
    tests='Kombos.Tests/SettingsStoreTests.cs'
    edit(tests,'        [Fact]\n        public void Save_ThenLoad_RoundTripsPlainFields()','''        [Theory]
        [InlineData("never",false,false,false)]
        [InlineData("once",false,false,true)]
        [InlineData("once",true,false,false)]
        [InlineData("always",true,false,true)]
        [InlineData("always",false,true,false)]
        [InlineData("invalid",false,false,false)]
        public void IntroPolicy(string mode,bool attempted,bool minimized,bool expected)
        {
            Assert.Equal(expected,AppSettings.ShouldShowIntro(mode,attempted,minimized));
        }
        [Fact]
        public void IntroPolicyDefaultsAndPersistence()
        {
            Assert.Equal("never",new AppSettings().IntroMode);
            Assert.Equal("never",AppSettings.NormalizeIntroMode("invalid"));
            var dir=Path.Combine(Path.GetTempPath(),"kombos-intro-"+Guid.NewGuid().ToString("N"));
            try
            {
                var path=Path.Combine(dir,"settings.json");
                SettingsStore.SaveTo(path,new AppSettings{IntroMode="once",IntroAttempted=true});
                var saved=System.Text.Json.JsonSerializer.Deserialize<AppSettings>(File.ReadAllText(path))!;
                Assert.Equal("once",saved.IntroMode);Assert.True(saved.IntroAttempted);
                Assert.False(AppSettings.ShouldShowIntro(saved.IntroMode,saved.IntroAttempted,false));
            }
            finally{if(Directory.Exists(dir))Directory.Delete(dir,true);}
        }
        [Fact]
        public void Save_ThenLoad_RoundTripsPlainFields()''')
    return files
