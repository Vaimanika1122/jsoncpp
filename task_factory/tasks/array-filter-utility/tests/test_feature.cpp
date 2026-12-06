#include <json/value_filter.h>
#include <cassert>
struct Positive { bool operator()(const Json::Value& v) const { return v.isNumeric() && v.asDouble()>0; } };
int main(){Json::Value a(Json::arrayValue);a.append(-1);a.append(0);a.append(3);a.append(4);Json::Value b=Json::filterArray(a,Positive());assert(b.size()==2&&b[0u].asInt()==3&&b[1u].asInt()==4);assert(a.size()==4);Json::Value none=Json::filterArray(a,[](const Json::Value&){return false;});assert(none.empty());return 0;}
