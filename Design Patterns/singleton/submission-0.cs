public class Singleton {
    public static Singleton _instance;
    private string value=null;
    private Singleton() {
      
    }

    public static Singleton getInstance() {
        if(_instance==null)
        {
            _instance=new Singleton();
        }
        return _instance;
    }

    public string getValue() {
        return value;
    }

    public void setValue(string value){
        this.value=value;
    }
}
