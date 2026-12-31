public class Refresher {
    String surname; // these are fields which can be filled in another class when called this class with a public method

    public static void main(String args[]){
        int myVar=1;
        double myvar1=2.5; // cant call a method on primitive var
        char myvar2='J';  //8 primitive types in total in java and different colors 
        String myvar3="PRiyash";
        System.out.println(myVar*myvar1+myvar3.length());
        mmethoddeclaraation(myvar3); // passing a vvalue to a method
        Refresher object=new Refresher();
        object.returnmethod(myvar2);



    }

    public static void mmethoddeclaraation(String name) // delcared this method public to accesss from another java file 
    {
        String surname;
        System.out.print(name);
    }
    public char returnmethod(char name) // here static is absent which means to call it we first have to make an object 
    {
        return name;
    } 
    
}
