// 简单的加密解密
function encrypt(str, key = 6) {
  if(str == null) return "";
  let encrypted = "";
  for (let i = 0; i < str.length; i++) {
    let charCode = str.charCodeAt(i) + key;
    encrypted += String.fromCharCode(charCode);
  }
  return encrypted;
}

function decrypt(str, key = 6) {
  if(str == null) return "";
  let decrypted = "";
  for (let i = 0; i < str.length; i++) {
    let charCode = str.charCodeAt(i) - key;
    decrypted += String.fromCharCode(charCode);
  }
  return decrypted;
}
export const Encrypt =  {
  encrypt,
  decrypt,
};
