import {Ajv} from 'ajv';
import { readFileSync } from "fs";

const schema = JSON.parse(readFileSync("./ex-schema.json", "utf-8"));
const exampleSpec1 = JSON.parse(readFileSync("./ex-spec-1.json", "utf-8"));
const exampleSpec2 = JSON.parse(readFileSync("./ex-spec-2.json", "utf-8"));

const ajv = new Ajv();
const validateSchema = ajv.compile(schema);

function testSpec(spec, specName) {
    const valid = validateSchema(spec);
    if (valid) {
        console.log(`${specName} is a valid specification`);
    } else {
        console.error(`${specName} is a invalid specification`);
    }
}

testSpec(exampleSpec1, 'Specification 1')
testSpec(exampleSpec2, 'Specification 2')
