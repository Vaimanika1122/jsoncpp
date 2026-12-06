#include <json/reader.h>
#include <json/writer.h>
#include <cassert>
#include <memory>
int main(){Json::CharReaderBuilder b;Json::Value v;Json::String e;const char s[]="{\"n\":1}";std::unique_ptr<Json::CharReader> r(b.newCharReader());assert(r->parse(s,s+sizeof(s)-1,&v,&e));Json::StreamWriterBuilder w;Json::String o=Json::writeString(w,v);Json::Value q;std::unique_ptr<Json::CharReader> r2(b.newCharReader());assert(r2->parse(o.data(),o.data()+o.size(),&q,&e));assert(q==v);return 0;}
