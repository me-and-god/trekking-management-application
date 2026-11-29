import mainImage from "../public/main_.png";
import line from "../public/line.png";
import bottomImage from "../public/bottom.png"
import MountainIcon from "../public/mountainIcon.png";
import locationIcon from "../public/locationIcon.png";
import icon from "../public/icon.png";
import Image from "next/image";
import Link from "next/link";
import { ArrowRight, CalendarDays, ChartNoAxesColumn, ChartNoAxesColumnIncreasing, Clock3, Dot, Heart, Landmark, MapPin, MoveRight, Play, Search, UserRoundGroup, Users } from "lucide-react";
import TreksLocation from "@/components/landingpage/TreksLocation";




export default async function Home() {



  return (
<div className="relative flex flex-col h-screen">
  <div className="relative  z-10 h-[50%] w-full overflow-hidden py-2">
    {/* Background Image */}
    <Image
      src={mainImage}
      alt="Hero background"
      fill
      priority
      placeholder="blur"
      className="-z-10 object-cover object-center"
    />

    {/* Foreground Content */}
    <div className="flex w-full flex-col"> 

      {/* Header bar */}
      <div className="flex items-center justify-between w-full px-20 h-[20%]">
        
        {/* Icon */}
        <div className="flex flex-row items-center gap-3">
          <Image src={icon} alt="icon" height={100} />
          <div>
            <h1 className="text-2xl font-black">TMA</h1>
            <h1 className="font-semibold">Trekking Management</h1>
          </div>
        </div>

        {/* Page routes */}
        <div className="flex flex-row items-center gap-10 font-bold">
          <Link href="/" className="hover:scale-115 transition duration-300 ease-in-out tracking-widest">Home</Link>
          <Link href="/trek" className="hover:scale-115 transition duration-300 ease-in-out tracking-widest">Trek</Link>
          <Link href="/about" className="hover:scale-115 transition duration-300 ease-in-out tracking-widest">About</Link>
          <Link href="/dashboard" className="hover:scale-115 transition duration-300 ease-in-out tracking-widest">Dashboard</Link>
          <Link href="/contact" className="hover:scale-115 transition duration-300 ease-in-out tracking-widest">Contact</Link>
        </div>

        {/* Search and Login */}
        <div className="flex items-center gap-6">
          <button className="hover:scale-115 transition duration-300 ease-in-out"><Search /></button>
          <Link href="/login" className="font-semibold bg-amber-500 p-1 px-3 rounded-2xl hover:scale-115 transition duration-300 ease-in-out">Login</Link>
          <Link href="/register" className="font-semibold bg-amber-500 p-1 px-3 rounded-2xl flex gap-1 items-center hover:scale-115 transition duration-300 ease-in-out">
            <Users />Register
          </Link>
        </div>

      </div>



      {/* The punch lines */}
      <div className="h-max flex flex-col gap-5 ml-20 mt-10"> 
        <div className="flex gap-5 justify-start items-center">
          <h1 className="font-semibold text-amber-500">EXPLORE</h1>
          <Dot className="font-semibold text-amber-500"/>
          <h1 className="font-semibold text-amber-500">TREK</h1>
          <Dot className="font-semibold text-amber-500"/>
          <h1 className="font-semibold text-amber-500">DISCOVER</h1>
        </div>

        <div>
          <h1 className="text-7xl font-extrabold">Your Next Adventure</h1>
          <h1 className=" text-amber-500 text-7xl  font-extrabold">Awaits</h1>
        </div>

        <div  className="tracking-wide">
          Join thirilling treks, explore breathtaking destinations <br />and be a part of an adventurous community.
        </div>

        <div className="flex gap-10 items-center justify-start">
          <Link href={""} className=" flex flex-row items-center gap-2 text-black font-semibold bg-amber-500 p-2 px-3 rounded-2xl hover:scale-115 transition duration-300 ease-in-out"><h1>Explore Treks</h1> <MoveRight /></Link>
          <Link href={""} className="flex gap-3 items-center"> <Play size={50} className="bg-black/30 border p-2 rounded-full hover:scale-115 transition duration-300 ease-in-out"/><h1>Watch Video</h1></Link>
        </div>
      </div>
    </div>
  </div>



  {/* flotating btw search bar */}
  <div className="px-5 text-black flex-row gap-5 outline-none absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 z-40 rounded-4xl flex justify-center items-center bg-white shadow-[0_0_10px_2px_rgba(0,0,0,0.7)] py-2">  
    <div className="flex gap-1 items-center justify-center text-[14px] font-semibold"><Image src={MountainIcon}height={30} alt="mountain icon"/><h1>Search Treks</h1></div>
    <Image src={line} alt="line" height={30} className="opacity-30"></Image>
    <div className="flex gap-1 items-center justify-center text-[14px] font-semibold"><Image src={locationIcon} height={30} alt="location icon"/><h1>All locations</h1></div>
        <Image src={line} alt="line" height={30} className="opacity-30"></Image>
    <div className="flex gap-1 items-center justify-center text-[14px] font-semibold"><ChartNoAxesColumn /><h1>All Difficulties</h1></div>
        <Image src={line} alt="line" height={30} className="opacity-30"></Image>
    <div className="flex gap-1 items-center justify-center text-[14px] font-semibold"><CalendarDays /><h1>Duration</h1></div>
        <Image src={line} alt="line" height={30} className="opacity-30"></Image>
    <div className="flex gap-1 items-center justify-center text-[14px] font-semibold  bg-amber-500 p-2 px-3 rounded-4xl hover:scale-115 transition duration-300 ease-in-out"><Search/> Search</div>
  </div>

  <div className="relative z-10 h-[50%] bg-amber-100">

        {/* Background Image */}
    <Image
      src={bottomImage}
      alt="Hero background"
      fill
      priority
      placeholder="blur"
      className="-z-10 object-cover object-bottom"
    />


    {/* sections */}
    <div className="flex flex-row gap-2 items-center justify-between mt-20">
      <div className="w-[25%] flex flex-col gap-3 mt-10 px-10">

        <h1 className="text-amber-500 font-semibold">FEATURED TREKS </h1>

        <div  className="flex flex-col text-black text-4xl font-extrabold">
          <h1>Discover Our</h1>
          <h1>Popular Treks</h1>
        </div>

        <h1 className="text-black font-semibold">From serene vallelys to challenging peaks, explore our handpicked treks for every adventurer.</h1>

        <div className="flex">
          <Link href={""} className=" flex flex-row items-center gap-2 text-white font-semibold bg-emerald-950 p-2 px-3 rounded-2xl hover:scale-105 transition duration-300 ease-in-out"><h1>View All Treks</h1> <MoveRight /></Link>
        </div>


      </div>


        {/* locations sections */}
        <TreksLocation/>

    </div>
  </div>
</div>
  );
}
