import java.nio.file.*;
import org.apache.jena.query.*;
import org.apache.jena.rdf.model.*;
import org.apache.jena.riot.RDFDataMgr;
class Check {
 public static void main(String[] args) throws Exception {
  var root=Path.of(args[0]);
  var data=root.resolve("data");
  var queries=Files.list(root.resolve("queries")).sorted().toList();
  var onto=Files.list(Path.of(args[1])).filter(f->f.toString().endsWith(".ttl")).toList();
  for(var file:Files.walk(data).filter(f->f.toString().endsWith(".promoted.ttl")).sorted().toList()){
    var name=file.getParent().getFileName()+"-"+file.getFileName().toString().split("\\.")[0];
    var dest=Files.createDirectories(root.resolve("results/"+name));
    Model m=RDFDataMgr.loadModel(file.toString());
    for(var src:onto) RDFDataMgr.read(m,src.toString());
    for(var q:queries){
      var query=q.getFileName().toString().replace(".rq","");
      try(var exec=QueryExecutionFactory.create(Files.readString(q),m);
          var output=Files.newOutputStream(dest.resolve(query+".tsv"))){
        ResultSetFormatter.outputAsTSV(output,exec.execSelect());
      }
    }
    System.out.println(name+" done");
    m.close();
  }
 }
}
