// The tour of "Trump, Epstein and the Teen Pageants": one step per control, in the order a reader meets them.
// Engine: tour.js (shared with the other apps). Each step sets its own scene through window.APP,
// so Back and Next work in any order.
(function(){
'use strict';
var STEPS = [
  {at:'#map', say:'Mar-a-Lago, Trump\'s club in Palm Beach. The gold circle counts the flights the pilot\'s log lists him on with Jeffrey Epstein: eight, from 1993 to 1997.',
    act:function(){ APP.tab('legendPane'); APP.tab('tabNow'); APP.step('fly93a'); }},
  {at:'#play', say:'Play runs the story from 1991, one step per event: the model contest, his remarks, the flights, the pageants, the accusations, the courts and the files.'},
  {at:'#speed', say:'Change the playback speed: 1, 2, 4 or half speed.', click:true},
  {at:'#back', say:'Step back or forward one event at a time.'},
  {at:'#chart', say:'The timeline. Triangles are his own words; the violet band is the span of his logged flights, the pink band his years owning the pageants. Click a date to go there.'},
  {at:'#stats', say:'Running totals to the step on show. A gold dot marks a number this step changed.'},
  {at:'#map', say:'A quote, when the step has one, appears on the map with who said it, where and when. On a phone it is in the card under the map.',
    act:function(){ APP.step('nymag'); }},
  {at:'#card', say:'What happened, in plain words, with every source linked and a news video where one exists. Videos play only when you press them. Steps of the 1990s count the days to his nearest logged flight.',
    act:function(){ APP.step('missusa97'); }},
  {at:'#map', say:'Pink dots are the 56 pageants he owned, each appearing as it is held. Point at one for its date and venue.',
    act:function(){ APP.step('sold'); }},
  {at:'#tabPeople', say:'People says what is on the record about each person, and the answer. An allegation is not a finding. Click one to open the step and its sources.',
    act:function(){ APP.tab('tabPeople'); }},
  {at:'#key', say:'The legend is the layer list. Switch off the counter, the pageants or the quotes, or tap a kind of line to hide it.',
    act:function(){ APP.reset(); APP.tab('legendPane'); }},
  {at:'#tools', say:'Follow keeps the camera on the story; turn it off to move the map yourself. My location shows where you are against the story\'s places.'},
  {at:'#nav', say:'Turn, tilt and zoom. Hold a button to keep going. The arrow keys pan; Shift and the arrows turn and tilt; + and - zoom.'},
  {at:'#aboutBtn', say:'Where every date and quote comes from, and what the map leaves out on purpose.'}
];

function start(){ document.getElementById('intro').style.display = 'none'; Tour.start(STEPS, {seen:'trump-epstein-tour-seen', done:function(){ APP.reset(); }}); }
['tourBtn', 'introTour', 'tourTop'].forEach(function(id){ document.getElementById(id).addEventListener('click', start); });
})();
