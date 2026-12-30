"""Frases que el PDF del temario de Databricks dejó con las palabras pegadas: las separa en res/raw/temario_db.json.
Se puede lanzar las veces que haga falta (después de construye.py o de extra.py)."""
import os
R = [
 ("Ana pulsa Runen un notebook", "Ana pulsa Run en un notebook"),
 ("DatabricksUnit", "Databricks Unit"),
 ('"UnequipodeanalistaslanzaconsultasSQLadhocyusadashboards; quierenquearranqueensegundos."→', '"Un equipo de analistas lanza consultas SQL ad hoc y usa dashboards; quieren que arranque en segundos." →'),
 ('"Unpipelinediariode3horasenPySpark,concostemínimo."→', '"Un pipeline diario de 3 horas en PySpark, con coste mínimo." →'),
 ('"EljobusaunalibreríaJavainstaladaconinitscript."→', '"El job usa una librería Java instalada con init script." →'),
 ("(New→Addoruploaddata→ Createormodifytable)", "(New → Add or upload data → Create or modify table)"),
 ("(Catalog→volumen→Upload)", "(Catalog → volumen → Upload)"),
 ("changedatacapture", "change data capture"),
 ("JavaDatabaseConnectivity", "Java Database Connectivity"),
 ("OpenDatabaseConnectivity", "Open Database Connectivity"),
 ("personalaccesstoken", "personal access token"),
 ('"UnaempresarecibeenADLSunos2millonesdeficherosJSONaldía, cuyoesquemacambiaamenudo.Quierenprocesarloscadahoraconel mínimocoste."', '"Una empresa recibe en ADLS unos 2 millones de ficheros JSON al día, cuyo esquema cambia a menudo. Quieren procesarlos cada hora con el mínimo coste."'),
 ('"UnanalistaquesolosabeSQLdebecargarcadadíaunos30CSV quelleganaunvolumen;avecessereintentaeljob."→', '"Un analista que solo sabe SQL debe cargar cada día unos 30 CSV que llegan a un volumen; a veces se reintenta el job." →'),
 ('"LosdatosdeoportunidadesdeSalesforcedebenllegarcadadía conelmínimomantenimiento."→', '"Los datos de oportunidades de Salesforce deben llegar cada día con el mínimo mantenimiento." →'),
 ('"UnabasededatosMySQLinternade400millonesdefilas;solo interesanloscambiosdeldía."→', '"Una base de datos MySQL interna de 400 millones de filas; solo interesan los cambios del día." →'),
 ('"EventosdeclicsenKafkaquedebenverseeneldashboarden segundos."→', '"Eventos de clics en Kafka que deben verse en el dashboard en segundos." →'),
 ("tablealreadyexists", "table already exists"),
 ("AdaptiveQueryExecution", "Adaptive Query Execution"),
 ("(upstreamfailed)", "(upstream failed)"), ("Upstreamfailed·", "Upstream failed ·"), ("Upstreamfailedno", "Upstream failed no"), ("Upstreamfailed", "Upstream failed"),
 ("Allsucceeded", "All succeeded"), ("Atleastonefailedsolo", "At least one failed solo"), ("Atleastone failed(4.1)", "At least one failed (4.1)"),
 ("externallocationde Unity", "external location de Unity"), ("tableupdatesobre", "table update sobre"),
 ("Runnowwithdifferentparameterslanza", "Run now with different parameters lanza"), ("Runnowwithdifferentparameters", "Run now with different parameters"),
 ("no Runnow.", "no Run now."), ("dynamic valuereferences", "dynamic value references"),
 ("Create→Gitfolder", "Create → Git folder"), ("Createbranch", "Create branch"), ("Commit&Push(Databricks)", "Commit & Push (Databricks)"), ("Commit&Push", "Commit & Push"),
 ("Settings→Linkedaccounts", "Settings → Linked accounts"), ("policies(beta)", "policies (beta)"),
 ("Attribute-BasedAccessControl", "Attribute-Based Access Control"), ("all- purpose", "all-purpose"), ("append- only", "append-only"),
]
if __name__ == "__main__":
    ruta = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "res", "raw", "temario_db.json")
    t = o = open(ruta, encoding="utf-8").read()
    n = 0
    for a, b in R:
        a, b = a.replace('"', '\\"'), b.replace('"', '\\"')
        n += t.count(a); t = t.replace(a, b)
    if t != o: open(ruta, "w", encoding="utf-8").write(t)
    print("Separadas:", n)
