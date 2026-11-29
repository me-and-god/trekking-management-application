import { Dot, Heart, MapPin, Clock3, ChartNoAxesColumnIncreasing, UserRoundGroup,  ArrowRight } from "lucide-react"

import Image from "next/image";
import image1 from "../../public/treks/trek1.jpg"
import image2 from "../../public/treks/trek2.jpg"
import image3 from "../../public/treks/trek3.jpg"
import Link from "next/link";


const TreksLocation = () => {
    const TreksData = [
  {
    img: image1,
    status: "Open",
    like: true,
    trekname: "Everest Camp Trek",
    location: "Nepal",
    duration: "10 Days",
    level: "Hard",
    slots: 28,
    price: 499
  },
  {
    img: image2,
    status: "Closed",
    like: false,
    trekname: "Kilimanjaro Challenge",
    location: "Tanzania",
    duration: "7 Days",
    level: "Moderate",
    slots:39,
    price: 749
  },
  {
    img: image3,
    status: "Open",
    like: true,
    trekname: "Valley View Trek",
    location: "Uttarkhand, India",
    duration: "10 Days",
    level: "Hard",
    slots: 0,
    price: 399
  }
]
  return (
      <div className=" flex max-h-full w-[75%] justify-evenly">


        {TreksData.map((Trek) => (
        <div key={Trek.trekname} className="relative h-75 w-100 rounded-2xl overflow-hidden shadow-[0_0_10px_10px_rgba(0,0,0,0.5)]">
          <div className="h-[80%] relative flex  overflow-hidden z-10">
            <Image src={Trek.img}fill priority alt={Trek.trekname} className="-z-10 object-cover object-center"/>

            <div className="flex flex-col justify-between w-full p-3 bg-linear-0 from-white via-white/40 via-15% to-transparent to-35%">
                <div className="flex flex-row justify-between  items-center">

                  <div className="bg-green-600 flex rounded-4xl justify-evenly items-center p-1 pr-3">
                    <Dot strokeWidth={7} className="font-extrabold"/>
                    <h1 className="text-[14px] font-semibold">{Trek.status}</h1>
                  </div>

                  <Heart size={30}/>
                </div>
                <div className="flex flex-col gap-2">
                  <h1 className="font-bold text-[18px] tracking-wide">{Trek.trekname}</h1>
                  <div>
                    <div className="flex flex-col">
                      <div className="flex justify-between mr-50">
                        <div className="flex gap-1 items-center"><MapPin strokeWidth={3} className="text-amber-600"/> <h1 className="text-[13px] font-semibold">{Trek.location}</h1> </div>
                        <div className="flex gap-1 items-center"><Clock3 strokeWidth={3} className="text-amber-600"/><h1 className="text-[13px] font-semibold">{Trek.duration}</h1></div>
                      </div>
                      <div className="flex gap-1 items-center"><ChartNoAxesColumnIncreasing strokeWidth={3} className="text-amber-600"/><h1 className="text-[13px] font-semibold">{Trek.level}</h1></div>
                    </div>
                  </div>
                </div>
            </div>
          </div>


          
          <div  className="flex justify-between items-center px-5 bg-amber-50 h-[20%]">
            <div className="flex gap-2">
              <UserRoundGroup className="text-black fill-black"/>
              <h1 className="text-[16px] text-black font-semibold">{Trek.slots} Slots left</h1>
            </div>
            <div className="flex items-center gap-2">
              <h1 className="text-black font-extrabold text-2xl">${Trek.price}</h1>
              <Link href={"klh"}>
                <ArrowRight strokeWidth={3} className="bg-amber-600 rounded-full "/>
              </Link>
            </div>
          </div>
        </div>
        ))}
      </div>
  )
}

export default TreksLocation