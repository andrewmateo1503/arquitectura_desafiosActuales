'use strict';

module.exports.hello = async (event) => {
  // Extract query parameters
  const queryParams = event.queryStringParameters || {};
  const name = queryParams.name || 'Usuario';

  return {
    statusCode: 200,
    headers: {
      'Content-Type': 'application/json',
      'Access-Control-Allow-Origin': '*'
    },
    body: JSON.stringify({
      message: `Hola ${name} desde Serverless`
    }),
  };
};
