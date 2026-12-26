window.STORY = {
 "Film1": [
  {
   "id": "f1a",
   "t": 0.0,
   "title": "A mine hoist",
   "text": "This is a small mine hoist. A horizontal arm, called the boom, is pinned to a wall. A sloping steel bar, called the tie, holds up the far end. A load of twenty kilonewtons hangs from that end. We will use this one hoist to connect three of your subjects."
  },
  {
   "id": "f1b",
   "t": 18.87,
   "title": "Free body diagram of the end joint",
   "text": "Start with statics. Cut out the joint at the end of the boom and draw every force on it. The load pulls straight down. The tie pulls up and back along its own length, with a force we call T. The boom is squashed, so it pushes outward on the joint, with a force we call C."
  },
  {
   "id": "f1c",
   "t": 37.7,
   "title": "Split T into components",
   "text": "The tie sits at thirty degrees. Split its pull into two components. The upward part is T times sine thirty. The backward part is T times cosine thirty."
  },
  {
   "id": "f1d",
   "t": 51.47,
   "title": "Balance each direction",
   "text": "The joint stays still, so the forces balance in each direction. Upward, T sine thirty equals twenty. Sine of thirty is one half, so T is forty kilonewtons. Sideways, C equals T cosine thirty, which is about thirty four point six."
  },
  {
   "id": "f1e",
   "t": 71.1,
   "title": "The same balance as a matrix",
   "text": "Now write the same two balance equations as a matrix. The unknowns are T and C. The determinant of this matrix is sine theta, where theta is the angle of the tie."
  },
  {
   "id": "f1f",
   "t": 84.9,
   "title": "Lower the tie and T grows",
   "text": "Lower the tie slowly and watch both quantities. The upward share gets smaller, so T must grow to carry the same load. At fourteen and a half degrees, T has doubled to eighty kilonewtons."
  },
  {
   "id": "f1g",
   "t": 101.37,
   "title": "Flat tie: determinant is zero",
   "text": "When the tie is flat, the determinant is zero. The matrix is singular, and for this load the equations have no solution. The hoist tells you the same thing. A flat tie has no upward pull at all, so it cannot hold the load."
  }
 ],
 "Film2": [
  {
   "id": "f2a",
   "t": 0.0,
   "title": "Inside the tie",
   "text": "The tie carries forty kilonewtons. Imagine cutting straight through it. The cut face is a square, twenty millimetres on each side, so its area is four hundred square millimetres."
  },
  {
   "id": "f2b",
   "t": 13.03,
   "title": "Stress = force / area",
   "text": "Stress is force shared over area. Forty thousand newtons over four hundred square millimetres gives one hundred newtons on every square millimetre. We call that one hundred megapascals."
  },
  {
   "id": "f2c",
   "t": 28.8,
   "title": "Strain = stretch / original length",
   "text": "The bar also stretches a tiny amount. Strain is the stretch divided by the original length. It is a fraction, so it has no units."
  },
  {
   "id": "f2d",
   "t": 39.2,
   "title": "The stress-strain curve",
   "text": "Materials engineers pull a bar in a machine and plot stress against strain. The first part is a straight line. Let go anywhere on this line and the bar springs back."
  },
  {
   "id": "f2e",
   "t": 53.63,
   "title": "Slope: Young's modulus E",
   "text": "How steep is that line? Slope is the change in stress over the change in strain. In mathematics that is a derivative. In materials it has a name, Young's modulus, written E. For steel it is about two hundred thousand megapascals."
  },
  {
   "id": "f2f",
   "t": 73.27,
   "title": "Our tie on the curve",
   "text": "Our tie sits here, at one hundred megapascals. The steel yields at two hundred and fifty, where it begins to stay stretched. Two hundred and fifty divided by one hundred gives a factor of safety of two point five."
  },
  {
   "id": "f2g",
   "t": 88.9,
   "title": "Area: stored energy",
   "text": "Now look underneath the line. Add up thin strips of stress times a small strain. That sum is an integral, and it equals the energy stored in each cubic metre. Up to yield the shape is a triangle, so the area is half the base times the height. Your materials notes call this resilience."
  }
 ],
 "Film3": [
  {
   "id": "f3a",
   "t": 0.0,
   "title": "Zoom in to a crystal",
   "text": "Zoom in to the metal until you can see its atoms. They sit in a repeating pattern. We will use a face centred cubic crystal, like copper or aluminium, because its pattern is easy to draw. The steel in our tie has a different pattern, and the same method works for it."
  },
  {
   "id": "f3b",
   "t": 18.47,
   "title": "Layers slide: slip",
   "text": "When a metal stays bent, layers of atoms have slid over one another. That sliding is called slip. The question is how much of our pull acts along the layer."
  },
  {
   "id": "f3c",
   "t": 31.87,
   "title": "A block on a ramp",
   "text": "You have met this before in statics. A block sits on a ramp, and its weight splits into two parts. One part presses into the surface. The other part pulls along the surface, and only that part makes the block slide."
  },
  {
   "id": "f3d",
   "t": 47.23,
   "title": "A normal vector describes the plane",
   "text": "Do the same for the crystal. This triangle is a slip plane. The arrow standing straight out of it is its normal vector, with components one, one, one. In materials the same three numbers name the plane. They are its Miller indices."
  },
  {
   "id": "f3e",
   "t": 66.23,
   "title": "The dot product finds the angles",
   "text": "Our pull points along the vertical edge. A dot product compares two directions. Divide it by both lengths, and you have the cosine of the angle between them. Pull with normal gives one over root three. Pull with the slip direction gives one over root two."
  },
  {
   "id": "f3f",
   "t": 84.13,
   "title": "Stress along the slip direction",
   "text": "One cosine appears because the tilted plane has a larger area. The other appears because only part of the force points along the slip direction. Multiply them, and the slip stress is about zero point four one times our one hundred megapascals. That is about forty one."
  },
  {
   "id": "f3g",
   "t": 103.97,
   "title": "Largest at 45 degrees",
   "text": "Now tilt the plane. In a flat picture, the slip stress is half of the pull stress times the sine of twice the angle. Its slope is zero at forty five degrees, so that is the maximum. This is why a stretched metal bar often shows sliding lines near forty five degrees."
  }
 ],
 "Film4": [
  {
   "id": "f4a",
   "t": 0.0,
   "title": "The walkway beam",
   "text": "Beside the hoist is a walkway. Its beam is four metres long, with a support at each end. The load is spread evenly, ten kilonewtons on every metre. The total is forty, so each support pushes up with twenty."
  },
  {
   "id": "f4b",
   "t": 16.67,
   "title": "Shear: add up the load",
   "text": "Walk along the beam from the left and keep a running total of the vertical forces. You start with twenty up. Every metre takes away ten. This running total is the shear force, and it falls in a straight line, through zero at the middle."
  },
  {
   "id": "f4c",
   "t": 33.53,
   "title": "Moment: add up the shear",
   "text": "Now keep a running total of the area under the shear graph. That gives the bending moment. It climbs while the shear is positive, and it stops climbing where the shear is zero. The peak is twenty kilonewton metres."
  },
  {
   "id": "f4d",
   "t": 50.37,
   "title": "Integrate down, differentiate up",
   "text": "So the three graphs are linked by calculus. Integrate to go down the page, from load to shear to moment. Differentiate to come back up. A maximum moment is a point where the derivative, the shear, equals zero."
  },
  {
   "id": "f4e",
   "t": 65.23,
   "title": "Inside the beam",
   "text": "Bending squeezes the top of the beam and stretches the bottom. Along the middle there is no stress at all. The stress grows in proportion to the distance from the middle, which we call y."
  },
  {
   "id": "f4f",
   "t": 78.93,
   "title": "Second moment of area",
   "text": "To measure how well a shape resists bending, take each thin strip of area, multiply by y squared, and add them all up. This integral is the second moment of area, called I. Because y is squared, material far from the middle counts the most. Turn this plank on its side, and I becomes four times smaller."
  },
  {
   "id": "f4g",
   "t": 103.7,
   "title": "The material decides how it fails",
   "text": "Now choose the material. A ceramic resists squeezing well, but a small crack on the stretched face can run straight through it. Steel stretches first and gives a warning. A sandwich panel puts strong skins far from the middle, where y squared is large, and a light core between them."
  }
 ],
 "Film5": [
  {
   "id": "f5a",
   "t": 0.0,
   "title": "Lift after lift",
   "text": "The hoist works every day. Each lift loads the tie, then unloads it. Damage that builds up under repeated loading is called fatigue. It can break a bar at a stress that is safe for a single lift."
  },
  {
   "id": "f5b",
   "t": 14.9,
   "title": "Stress against number of lifts",
   "text": "Engineers test many bars and record the repeated stress, S, and the number of cycles to failure, N. On ordinary axes the curve drops steeply and then runs almost flat. It is hard to read."
  },
  {
   "id": "f5c",
   "t": 31.3,
   "title": "Take logs of both axes",
   "text": "The curve is close to a power law. S equals a constant times N to a power b. Take logs of both sides. Log S equals log of the constant, plus b times log N. That is the equation of a straight line, and its slope is the power."
  },
  {
   "id": "f5d",
   "t": 52.6,
   "title": "Read the line",
   "text": "For this example metal the power is minus one tenth. Rearrange for N, and the life depends on stress to the power of minus ten. Double the stress, and the life is divided by two to the power of ten, which is one thousand and twenty four."
  },
  {
   "id": "f5e",
   "t": 69.47,
   "title": "A crack ends it",
   "text": "The damage is a crack that grows a little with each lift. The danger at its tip is measured by K, which is stress times the square root of pi times the crack length. When K reaches the toughness of the material, the bar breaks."
  },
  {
   "id": "f5f",
   "t": 86.87,
   "title": "Follow one change through the hoist",
   "text": "Now put the whole hoist together. Someone lowers the tie from thirty degrees to fourteen and a half. Sine theta halves. The tension doubles. The stress doubles. For our example metal, the fatigue life falls by a factor of about one thousand."
  },
  {
   "id": "f5g",
   "t": 105.93,
   "title": "Walk along the hoist",
   "text": "To remember all this, walk along the hoist in your mind. At the joint, balance and determinants. In the bar, slope and area. In the crystal, dot products. On the beam, integrals. On the calendar, logarithms. At each stop, ask what each subject says."
  }
 ]
};
