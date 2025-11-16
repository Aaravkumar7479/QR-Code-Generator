import qrcode
import os

def generateQrCode(data,filename):
    """
    Generates a QR code from the given data and saves it to a file.
    """
    # Add .png extension if not present
    if not filename.lower().endswith('.png'):
        filename+='.png'

    # get the folder where this script/main.py  is saved
    script_directory = (           # variable that will store the folder path of this script
    os.path.dirname(               # takes a full file path and returns only the folder name
        os.path.abspath(           # converts a file path into its full absolute path
            __file__               # the current Python file name
        )
    )
)
    # Create the full path to save the file in the script's directory
    file_path=os.path.join(script_directory,filename)
    qr_image=qrcode.make(data)
    qr_image.save(file_path)
    print()
    print(f"✅ QR code saved successfully as {file_path}")

def main():
    print()
    print("   🔥🚀 Welcome to the QR Code Generator! 🚀   ")

    print()
    
    data_to_encode=input("Enter the url or text to encode in the QR code :")
    print()
    output_filename=input("Enter the file name for QR code image e.g. (my_qr) :")
    print()
    generateQrCode(data_to_encode,output_filename)

if __name__=="__main__":
    main()



