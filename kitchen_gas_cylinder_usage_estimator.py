"""LPG cylinder usage estimator."""
from datetime import date,timedelta
def daily_kg(burner_hours,simmer_share=0.3):
    # full flame ~0.18 kg/h, simmer ~0.08 kg/h
    return burner_hours*((1-simmer_share)*0.18+simmer_share*0.08)
def cylinder_life(kg=14.2,hours=2.5,simmer=0.3):
    return kg/daily_kg(hours,simmer)
def main():
    profiles=[("2 members, light cooking",1.5),("4 members, regular",2.5),
              ("6 members + tiffin",3.8),("Home bakery weekends",4.5)]
    price=950
    for label,hours in profiles:
        days=cylinder_life(hours=hours)
        print(f"{label:<28} {hours}h/day -> cylinder lasts {days:.0f} days, Rs.{price/days*30:.0f}/month")
    start=date(2026,12,1); days=cylinder_life(hours=2.5)
    print(f"\nCylinder connected {start}: book refill around {start+timedelta(days=days-5)}")
    print("Tips: pressure cooker, lid on pans, blue flame = clean burner.")
if __name__=="__main__": main()
