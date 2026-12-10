# Complexity

The function reads each event once and does a constant amount of work per event: one set lookup, one set insert, and one dict lookup. Dict and set operations are amortized constant time, so the whole pass is O(n) in the length of the list.

Memory is proportional to the distinct event ids plus the distinct shipment ids, not to the length of the list. A list that is mostly retries costs far less than n to retain. The input itself is not copied.

The result dict is built in a second pass over the shipments, which is O(s) and dominated by the scan pass whenever the list is larger than the set of shipments.

This stays linear as the list grows. There is no nested scan over shipments, and there is no sort. The bound holds as long as hashing the ids stays effectively constant, which it does for the short strings an event id and a shipment id are.
