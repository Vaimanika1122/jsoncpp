#include <json/value_flatten.h>
#include <cassert>
int main(){Json::Value v(Json::objectValue);v["user"]["name"]="Ada";v["user"]["meta"]["active"]=true;v["tags"].append("cpp");v["empty"]=Json::Value(Json::objectValue);Json::Value f=Json::flattenObject(v);assert(f["user.name"].asString()=="Ada");assert(f["user.meta.active"].asBool());assert(f["tags"][0u].asString()=="cpp");assert(f["empty"].isObject()&&f["empty"].empty());Json::Value s=Json::flattenObject(v,"/");assert(s["user/meta/active"].asBool());assert(v["user"]["name"].asString()=="Ada");return 0;}
