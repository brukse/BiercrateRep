
""" imports starts here """
import sys


def main():
    mycrate = Crate('olback')
    mycrate.Run()
    #myCrate.FillCrate()
    #myCrate.Print()


class Crate(object):
    """This is a biercrate"""

    """This is a biercrate constructor"""
    def __init__(self, cName):
        self.name = cName
        self.crate_content = list()
        self.unique_drinks = list()


    def FillUnique(self):
        self.unique_drinks.append(Bottle('Falcon', 20, 'Öl'))
        self.unique_drinks.append(Bottle('APA', 20, 'Öl'))
        self.unique_drinks.append(Bottle('IPA', 20, 'Öl'))
        self.unique_drinks.append(Bottle('Julmust', 10, 'Läsk'))
        self.unique_drinks.append(Bottle('Bingo', 10, 'Läsk'))
        self.unique_drinks.append(Bottle('Ramlösa', 10, 'Vatten'))
        self.unique_drinks.append(Bottle('Loka', 10, 'Vatten'))

    def Run(self):
        mnuSel = 1
        self.FillUnique()
        while mnuSel > 0:
            self.PrintMenu()
            try:
                mnuSel = int(input('Skriv en siffra: \n\r'))
            except ValueError:
                print('Ogiltigt val, skriv en siffra.')
                continue
            if mnuSel <= 0:
                break
            self.PySwitch(mnuSel)
            self.PrintCrate()

        #except Exception as exinst:
        #    print(exinst.args)
        #    print(exinst)



    def PrintMenu(self):
        print('Hej och välkomna till ölbacken')
        print('Menyval:')
        print('1: Fyll backen med unika flaskor, en av varje sort.')
        print('2: Fyll backen med slumpvisa flaskor.')
        print('3: Fyll backen med valda flaskor.')
        print('4: Byt en sort mot en annan.')
        print('5: ???????')
        print('6: ???????')
        print('7: ???????')
        print('8: Töm allt innehåll i backen.')
        print('9: Skriv ut innehållet i backen.')
        print('0: Avsluta.')

    def FillUniqueCrate(self):
        for b in self.unique_drinks:
            if b not in self.crate_content:
                self.FillCrate(b)

    def FillCrate(self,aBottle):
        self.crate_content.append(aBottle)

    def FillRandomCrate(self):
        print('Not implemented')

    def FillChosenBottles(self):
        print('Not implemented')

    def SwitchBottles(self):
        print('Not implemented')

    def EmptyCrate(self):
        self.crate_content = []

    def PrintCrate(self):
        for b in self.crate_content:
            print(b.bottleName , str(b.price) , b.drinktype)


    def PySwitch(self,mnuChoice):
        # map the inputs to the function blocks

        mnuoptions = {
            1 : self.FillUniqueCrate,
            2 : self.FillRandomCrate,
            3 : self.FillChosenBottles,
            4 : self.SwitchBottles,
            5 : self.NotImplemented,
            6 : self.NotImplemented,
            7 : self.NotImplemented,
            8 : self.EmptyCrate,
            9 : self.PrintCrate,
        }
        func = mnuoptions.get(mnuChoice, self.NotImplemented)
        return func()

    def NotImplemented(self):
        print('Not implemented')

class Bottle(object):
    """This is a Bottle"""
    def __init__(self, bottleName=None, price=None, drinktype=None):
        self.bottleName = bottleName
        self.price = price
        self.drinktype = drinktype


if __name__ == "__main__":
    sys.exit(int(main() or 0))
