#!/usr/bin/env node
import 'source-map-support/register';
import * as cdk from 'aws-cdk-lib';
import { StorageStack } from '../lib/stacks/storage-stack';

const app = new cdk.App();

// TODO: Replace with your AWS account and region
const env = {
  account: process.env.CDK_DEFAULT_ACCOUNT,
  region: process.env.CDK_DEFAULT_REGION || 'us-east-1',
};

new StorageStack(app, 'StorageStack', {
  env,
  description: 'Week 1: S3 Storage and Lambda handlers',
});
