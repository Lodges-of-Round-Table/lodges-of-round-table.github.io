"""Every Lodge of Round Table, past and present. Edit this file to update the Lodges page.

status:  "active"  – shown in the main directory
         "renamed" / "merged" / "closed" / "unknown" – shown under Former lodges
Fields:  name, no, meets, province, founded (year consecrated or warranted), url, link (link text),
         note (short line under the name), formerly (earlier names), change (date of rename/merger/closure),
         became (what it turned into), detail (notes for the Former lodges table)
"""

LODGES = [
  dict(name="Lodge of Round Table", no=9549, meets="Cardiff", province="South Wales", founded=1994, url="/cardiff-2026/", link="This site", pin=True),
  dict(name="Astolat Lodge", no=5848, meets="Weybourne House, Guildford", province="Surrey", founded=1942, url="https://astolat.org/history/", link="Website", note="Founded 1942 with members drawn from Round Table"),
  dict(name="Lodge of Harmony", no=7127, meets="Freemasons&rsquo; Hall, Park Street, Bristol", province="Bristol", founded=1952, url="https://www.bristolmasons.co.uk/lodges/#:~:text=The%20Lodge%20of%20Harmony", link="Province page", note="Founded 1951 at the request of Bristol&rsquo;s Round Tables"),
  dict(name="Round Table Lodge", no=7619, meets="London", province="Metropolitan", founded=1959),
  dict(name="Lodge of the Round Table", no=7762, meets="Leicester", province="Leicestershire &amp; Rutland", founded=1961, url="https://www.roundtable7762.org.uk/", link="Website"),
  dict(name="Lodge of the Round Table", no=7961, meets="Northfield, Birmingham", province="Worcestershire", founded=1964),
  dict(name="Round Table Lodge of Sussex", no=7965, meets="Brighton", province="Sussex", founded=1964, status="closed", change="", detail="Erased from the register."),
  dict(name="Round Table Lodge", no=8111, meets="Cleveleys", province="West Lancashire", founded=1967, status="merged", change="14 March 2007", became="Normoss Round Table Lodge No. 8741", detail="Amalgamated with Normoss Lodge, which took on the Round Table name."),
  dict(name="Round Table Lodge of Essex", no=8217, meets="Hutton", province="Essex", founded=1968, url="https://essexfreemasons.org.uk/calendar/l8217-round-table-lodge-of-essex-4-1713139200", link="Province calendar"),
  dict(name="Round Table Lodge of Lincolnshire", no=8240, meets="Horncastle", province="Lincolnshire", founded=1968, url="https://www.lincolnshirefreemasons.org/masonic-centres/", link="Province page"),
  dict(name="Round Table Lodge", no=8273, meets="Wednesbury", province="Staffordshire", founded=1969),
  dict(name="Round Table Lodge of Middlesex", no=8301, meets="Twickenham", province="Middlesex", founded=1969, url="http://www.roundtablelodgeofmiddlesex.org.uk", link="Website"),
  dict(name="North Staffordshire Round Table Lodge", no=8355, meets="Stoke-on-Trent", province="Staffordshire", founded=1971, url="https://www.nsrtl8355.co.uk/", link="Website"),
  dict(name="Lodge of the Round Table", no=8424, meets="Drapers Hall, Coventry", province="Warwickshire", founded=1972, url="https://warwickshirefreemasons.org.uk/useful-links/", link="Province links"),
  dict(name="Round Table Lodge of Norfolk", no=8600, meets="Norwich", province="Norfolk", founded=1974),
  dict(name="Round Table of Notts Lodge", no=8604, meets="Goldsmith Street, Nottingham", province="Nottinghamshire", founded=1974, url="https://www.nottinghamshiremasons.co.uk/craft-lodges/round-table-of-notts-lodge", link="Province page", formerly="Round Table Lodge of Nottinghamshire"),
  dict(name="Kentish Round Table Lodge", no=8685, meets="Sevenoaks", province="West Kent", founded=1976, url="https://kentishroundtablelodge.weebly.com/", link="Website"),
  dict(name="Round Table Lodge of Derbyshire", no=8725, meets="Dore, Sheffield", province="Derbyshire", founded=1976, url="https://www.derbyshiremason.org/lodges/round-table-lodge-of-derbyshire-8725/", link="Province page"),
  dict(name="Normoss Round Table Lodge", no=8741, meets="Poulton-le-Fylde", province="West Lancashire", founded=1977, status="closed", change="", detail="Founded as Normoss Lodge; took the Round Table name on merging with Round Table Lodge No. 8111 in 2007. Since erased from the register."),
  dict(name="Round Table Lodge of South Cheshire", no=8787, meets="Sandbach", province="Cheshire", founded=1977, status="unknown", change="", became="Sanbec Lodge (to confirm)", detail="Not found in current lodge records under this name. Hosted the 2008 Reunion in Chester."),
  dict(name="Table Fellowship Lodge", no=8989, meets="Surbiton", province="Surrey", founded=1981, url="https://tablefellowshiplodge.org.uk/", link="Website"),
  dict(name="Gloucestershire Round Table Lodge", no=9017, meets="Wotton-under-Edge", province="Gloucestershire", founded=1982, url="https://www.glosmasons.org.uk/lodges/gloucestershire-round-table-lodge-no-9017/", link="Province page"),
  dict(name="Round Table Lodge of South Derbyshire", no=9074, meets="Burton upon Trent", province="Derbyshire", founded=1983, url="https://www.derbyshiremason.org/lodges/round-table-lodge-of-south-derbyshire-9074/", link="Province page"),
  dict(name="Somerset Tablers Lodge", no=9075, meets="Ilminster", province="Somerset", founded=1983, url="https://www.somersetfreemasons.org/category/zlodges/9075/", link="Province page"),
  dict(name="The Shropshire Round Table Lodge", no=9104, meets="Shrewsbury", province="Shropshire", founded=1984, url="https://www.shropshiremasons.org.uk/craft-lodges/the-shropshire-round-table-lodge", link="Province page"),
  dict(name="Lodge of Fellowship", no=9123, meets="Derby area", province="Derbyshire", founded=1984, url="https://www.derbyshiremason.org/lodges/lodge-of-fellowship-9123/", link="Province page", note="Founded 1984 by 29 past and present Round Tablers"),
  dict(name="Round Table Lodge of Hertfordshire", no=9221, meets="St Albans", province="Hertfordshire", founded=1987, url="https://pglherts.org/province/lodges/round-table-lodge-of-hertfordshire/", link="Province page"),
  dict(name="Round Table Lodge of Suffolk", no=9276, meets="Ipswich", province="Suffolk", founded=1988),
  dict(name="West Essex Round Table Lodge", no=9310, meets="Chingford", province="Essex", founded=1989),
  dict(name="Lodge of King Arthur", no=9311, meets="Cunliffe Road, Ilkley", province="Yorkshire, West Riding", founded=1989),
  dict(name="Round Table Lodge of Oxfordshire", no=9509, meets="Oxfordshire", province="Oxfordshire", founded=1993, url="https://roundtablelodgeoxon.com/", link="Website"),
  dict(name="Louis Marchesi Lodge", no=9558, meets="Uffculme", province="Devonshire", founded=1994, note="Named after Round Table&rsquo;s founder"),
  dict(name="North Essex Round Table Lodge", no=9578, meets="Clacton-on-Sea", province="Essex", founded=1995),
  dict(name="Ridings Tablers Lodge", no=9586, meets="Beverley", province="Yorkshire North &amp; East Ridings", url="https://justbeverley.co.uk/articles/ridings-tablers-lodge", link="Profile"),
  dict(name="Round Table Thames Valley Lodge", no=9697, meets="Henley-on-Thames", province="Oxfordshire", founded=1999, url="https://henleyfreemasons.uk/round-table-thames-valley-lodge-no-9697/", link="Website"),
  dict(name="Round Table Lodge", no=9711, meets="Nairobi, Kenya", province="District of East Africa", founded=2000, note="Round Table connection to be confirmed"),
]
