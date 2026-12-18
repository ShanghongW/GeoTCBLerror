"""Regenerate the five main figures and the graphical abstract."""
import Fig1
import Fig2
import Fig3
import Fig4
import Fig5
import FigGraphicalAbstract


if __name__ == '__main__':
    for module in (
        Fig1,
        Fig2,
        Fig3,
        Fig4,
        Fig5,
        FigGraphicalAbstract,
    ):
        module.main()
        print(module.__name__, flush=True)
